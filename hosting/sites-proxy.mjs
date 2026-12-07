// Keep the original course URL and browser storage origin while GitHub publishes.
const UPSTREAM = new URL('https://orbitfold.github.io/quantumcomputingcourse/');

export default {
  async fetch(request) {
    if (!['GET', 'HEAD'].includes(request.method)) {
      return new Response('Method not allowed', {status: 405, headers: {Allow: 'GET, HEAD'}});
    }
    const incoming = new URL(request.url);
    const target = new URL(UPSTREAM);
    target.pathname = UPSTREAM.pathname + incoming.pathname.replace(/^\/+/, '');
    target.search = incoming.search;
    const headers = new Headers();
    // Do not forward visitor cookies, authorization, or identity headers.
    headers.set('Accept', request.headers.get('Accept') || '*/*');
    headers.set('Cache-Control', 'no-cache');
    try {
      const upstream = await fetch(target, {
        method: request.method, headers, redirect: 'manual',
        cf: {cacheTtl: 0, cacheEverything: false},
      });
      const responseHeaders = new Headers(upstream.headers);
      responseHeaders.delete('Set-Cookie');
      responseHeaders.set('Cache-Control', 'no-store');
      responseHeaders.set('X-Content-Type-Options', 'nosniff');
      const location = responseHeaders.get('Location');
      if (location) {
        const redirect = new URL(location, target);
        if (redirect.origin !== UPSTREAM.origin || !redirect.pathname.startsWith(UPSTREAM.pathname)) {
          return new Response('Unexpected upstream redirect', {status: 502});
        }
        responseHeaders.set('Location', '/' + redirect.pathname.slice(UPSTREAM.pathname.length) + redirect.search + redirect.hash);
      }
      return new Response(upstream.body, {
        status: upstream.status, statusText: upstream.statusText, headers: responseHeaders,
      });
    } catch {
      return new Response('The course is temporarily unavailable. Please try again shortly.', {
        status: 502, headers: {'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'no-store'},
      });
    }
  },
};
