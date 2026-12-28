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
  res.setHeader('Access-Control-Allow-Methods', 'GET,POST,OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type, X-Admin-Password');
  if (req.method === 'OPTIONS') { res.status(200).end(); return; }

  try {
    if (req.method === 'GET') {
      const data = await kv.get('announcement');
      res.status(200).json({
        ok: true,
        active: !!(data && data.active),
        text: (data && data.text) || '',
        link: (data && data.link) || '',
        image: (data && data.image) || '',
        updatedAt: (data && data.updatedAt) || '',
      });
      return;
    }

    if (req.method === 'POST') {
      if (!checkAuth(req)) { res.status(401).json({ ok: false, error: 'Unauthorized' }); return; }
      const { text, link, active, image } = req.body || {};
      if (image && (typeof image !== 'string' || image.length > 700000)) {
        res.status(400).json({ ok: false, error: 'Image is too large. Please use an image under 500 KB.' });
        return;
      }
      const data = {
        text: (text || '').slice(0, 200),
        link: (link || '').slice(0, 300),
        image: image || '',
        active: !!active,
        updatedAt: new Date().toISOString(),
      };
      await kv.set('announcement', data);
      res.status(200).json({ ok: true });
      return;
    }

    res.status(405).json({ ok: false, error: 'Method not allowed' });
  } catch (e) {
    res.status(500).json({ ok: false, error: 'Server error' });
  }
};
