const { Redis } = require('@upstash/redis');
const crypto = require('crypto');

const kv = Redis.fromEnv();

function checkAuth(req) {
  const password = req.headers['x-admin-password'] || (req.query && req.query.password);
  const expected = process.env.ADMIN_PASSWORD;
  if (!password || !expected) return false;
  const a = Buffer.from(String(password));
  const b = Buffer.from(String(expected));
  if (a.length !== b.length) return false;
  return crypto.timingSafeEqual(a, b);
}

module.exports = async (req, res) => {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'GET,POST,PATCH,OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type, X-Admin-Password');
  if (req.method === 'OPTIONS') { res.status(200).end(); return; }

  try {
    if (req.method === 'POST') {
      // Public: anyone can log a booking, same as a contact form.
      const { fields, form, page } = req.body || {};
      const id = 'b' + Date.now().toString(36) + Math.random().toString(36).slice(2, 7);
      const record = {
        id,
        fields: fields || {},
        form: form || 'unknown',
        page: page || '',
        status: 'new',
        submittedAt: new Date().toISOString(),
      };
      await kv.hset('bookings', { [id]: JSON.stringify(record) });
      await kv.zadd('bookings_index', { score: Date.now(), member: id });
      res.status(200).json({ ok: true, id });
      return;
    }

    if (req.method === 'GET') {
      if (!checkAuth(req)) { res.status(401).json({ ok: false, error: 'Unauthorized' }); return; }
      const ids = await kv.zrange('bookings_index', 0, -1, { rev: true });
      let list = [];
      if (ids.length) {
        const raws = await kv.hmget('bookings', ...ids);
        list = ids
          .map((id) => {
            const raw = raws ? raws[id] : null;
            if (!raw) return null;
            try { return typeof raw === 'string' ? JSON.parse(raw) : raw; }
            catch (e) { return null; }
          })
          .filter(Boolean);
      }
      res.status(200).json({ ok: true, bookings: list });
      return;
    }

    if (req.method === 'PATCH') {
      if (!checkAuth(req)) { res.status(401).json({ ok: false, error: 'Unauthorized' }); return; }
      const { id, status } = req.body || {};
      if (!id || !status) { res.status(400).json({ ok: false, error: 'Missing id/status' }); return; }
      const raw = await kv.hget('bookings', id);
      if (!raw) { res.status(404).json({ ok: false, error: 'Not found' }); return; }
      const record = typeof raw === 'string' ? JSON.parse(raw) : raw;
      record.status = status;
      await kv.hset('bookings', { [id]: JSON.stringify(record) });
      res.status(200).json({ ok: true });
      return;
    }

    res.status(405).json({ ok: false, error: 'Method not allowed' });
  } catch (e) {
    res.status(500).json({ ok: false, error: 'Server error' });
  }
};
