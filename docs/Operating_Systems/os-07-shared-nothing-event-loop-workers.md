---
title: "Shared-Nothing Event-Loop Workers"
tags: [nginx, epoll, accept, reverse-proxy, docker, cgroups]
---

# Shared-Nothing Event-Loop Workers

nginx replaces one-thread-per-connection with a few single-threaded worker processes, one per core, each running its own `epoll` loop over thousands of sockets. That part is in every introduction. Three corrections to the model I built on top of it, and two lessons from running it in containers, are not.

---

## There is no dispatcher: every worker accepts for itself

I pictured one central process owning `epoll` and handing ready sockets to workers. nginx has no such process. The master reads config, binds the listening socket, forks, and handles signals; it never touches a client. Every worker inherits the listening socket through `fork()`, runs its own `epoll`, and calls `accept()` itself. Whoever accepts a connection owns it until it closes: keep-alive requests, the connection it opens to the upstream, every HTTP/2 stream on it. Nothing moves between processes, so nothing needs a lock on the hot path.

The dispatcher model is real, just elsewhere: Netty's boss group, memcached's dispatcher thread. nginx lets the kernel be the dispatcher.

Ownership for life is also why `nginx -s reload` drops nothing. New workers start with the new config; old workers stop accepting, finish what they own, and exit.

## The only race is `accept()`, and it needs no lock

I assumed a mutex guarded a race over all network I/O. Only new connections are shared: after `accept()`, a client socket is registered in one worker's `epoll` and no other process ever sees it. `accept()` itself is atomic in the kernel, so a pending connection goes to exactly one caller and the losers get `EAGAIN`. The race wastes wake-ups (the thundering herd). It never breaks correctness.

The default has no lock at all: `accept_mutex` has been `off` since 1.11.3. On Linux, nginx uses `EPOLLEXCLUSIVE` so the kernel wakes one waiter, and `listen … reuseport` gives each worker its own listening socket for the kernel to hash connections across. Only workers waiting in `epoll_wait` can be woken, so new connections drift to workers with spare capacity without any scheduling code.

**Open:** count connections per worker under light load, default vs `reuseport`. CHANGES 1.21.6 fixed an uneven distribution under `EPOLLEXCLUSIVE`; is any imbalance left?

## Static files: CDNs use nginx, not the other way round

I assumed nginx serves files well because it "is a CDN". The causality runs the other way. `sendfile()` copies from the page cache straight to the socket without the bytes entering user space, the page cache keeps popular files in RAM, and the event loop makes thousands of concurrent downloads as cheap as idle connections. That is why CDN edges are built on it. A CDN is a network of caches; nginx is software that can be one node.

## A container's CPU limit does not hide the host's CPU count

nginx's own default is `worker_processes 1`, but the official Docker image sets `auto`, which counts the host's CPUs. On a host with about 190 CPUs, in a container limited to 64 MB and half a CPU, nginx started about 190 workers and was OOM-killed at startup. The cgroup throttles CPU time; it does not change what the process sees as the core count. The image's `NGINX_ENTRYPOINT_WORKER_PROCESSES_AUTOTUNE=1` caps workers at the cgroup CPU limit.

## Keep the proxy's limits looser than the app's

When nginx sits in front of an app server, set `client_max_body_size` above the app's upload limit and `proxy_read_timeout` above the app's own timeout. The app then answers every edge case with its documented error (413, an honest 503/504 body) instead of nginx cutting the request off with a generic page the client was never told about.
