import assert from 'node:assert/strict';
import {test} from 'node:test';
import worker from './sites-proxy.mjs';

test('proxy maps paths, preserves query strings and strips visitor credentials', async () => {
  globalThis.fetch = async (url, options) => {
    assert.equal(url.href, 'https://orbitfold.github.io/quantumcomputingcourse/module-01.html?q=effect');
    assert.equal(options.headers.get('Cookie'), null);
    assert.equal(options.headers.get('Authorization'), null);
    assert.equal(options.redirect, 'manual');
    return new Response('lesson', {headers: {'Set-Cookie': 'example=1', 'Content-Type': 'text/html'}});
  };
  const response = await worker.fetch(new Request('https://course.example/module-01.html?q=effect', {
    headers: {Cookie: 'private=1', Authorization: 'Bearer private'},
  }));
  assert.equal(await response.text(), 'lesson');
  assert.equal(response.headers.get('Set-Cookie'), null);
  assert.equal(response.headers.get('Cache-Control'), 'no-store');
});

test('redirects stay on the original course origin', async () => {
  globalThis.fetch = async () => new Response(null, {status: 301, headers: {Location: '/quantumcomputingcourse/downloads/'}});
  const response = await worker.fetch(new Request('https://course.example/downloads'));
  assert.equal(response.headers.get('Location'), '/downloads/');
  globalThis.fetch = async () => new Response(null, {status: 302, headers: {Location: 'https://elsewhere.example/'}});
  assert.equal((await worker.fetch(new Request('https://course.example/'))).status, 502);
});

test('HEAD and upstream 404 are preserved, writes rejected, network errors handled', async () => {
  globalThis.fetch = async (url, options) => {
    assert.equal(options.method, 'HEAD');
    assert.equal(url.pathname, '/quantumcomputingcourse/missing.html');
    return new Response(null, {status: 404});
  };
  assert.equal((await worker.fetch(new Request('https://course.example/missing.html', {method: 'HEAD'}))).status, 404);
  assert.equal((await worker.fetch(new Request('https://course.example/', {method: 'POST'}))).status, 405);
  globalThis.fetch = async () => {throw new Error('offline');};
  assert.equal((await worker.fetch(new Request('https://course.example/'))).status, 502);
});
