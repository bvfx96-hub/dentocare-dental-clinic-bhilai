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

function slugify(s) {
  return String(s).toLowerCase().trim()
    .replace(/[^a-z0-9\s-]/g, '')
    .replace(/\s+/g, '-')
    .replace(/-+/g, '-')
    .replace(/^-|-$/g, '')
    .slice(0, 80);
}

module.exports = async (req, res) => {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'GET,POST,DELETE,OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type, X-Admin-Password');
  if (req.method === 'OPTIONS') { res.status(200).end(); return; }

  try {
    const isAdmin = checkAuth(req);

    if (req.method === 'GET') {
      const all = await kv.hgetall('posts');
      let posts = Object.keys(all || {}).map((slug) => {
        const raw = all[slug];
        try { return typeof raw === 'string' ? JSON.parse(raw) : raw; }
        catch (e) { return null; }
      }).filter(Boolean);
      if (!isAdmin) posts = posts.filter((p) => p.status === 'published');
      posts.sort((a, b) => (b.date || '').localeCompare(a.date || ''));
      res.status(200).json({ ok: true, posts });
      return;
    }

    if (req.method === 'POST') {
      if (!isAdmin) { res.status(401).json({ ok: false, error: 'Unauthorized' }); return; }
      const { title, slug: slugIn, excerpt, body, status, editingId, image, link } = req.body || {};
      if (!title || !body) { res.status(400).json({ ok: false, error: 'Missing title or body' }); return; }
      const slug = slugify(editingId || slugIn || title);
      if (!slug) { res.status(400).json({ ok: false, error: 'Invalid slug' }); return; }
      if (image && (typeof image !== 'string' || image.length > 700000)) {
        res.status(400).json({ ok: false, error: 'Image is too large. Please use an image under 500 KB.' });
        return;
      }
      const post = {
        title, slug,
        excerpt: excerpt || '',
        body,
        image: image || '',
        link: (link || '').slice(0, 300),
        status: status === 'draft' ? 'draft' : 'published',
        date: new Date().toISOString().slice(0, 10),
        updatedAt: new Date().toISOString(),
      };
      await kv.hset('posts', { [slug]: JSON.stringify(post) });
      res.status(200).json({ ok: true, slug });
      return;
    }

    if (req.method === 'DELETE') {
      if (!isAdmin) { res.status(401).json({ ok: false, error: 'Unauthorized' }); return; }
      const slug = (req.query && req.query.slug) || (req.body && req.body.slug);
      if (!slug) { res.status(400).json({ ok: false, error: 'Missing slug' }); return; }
      await kv.hdel('posts', slug);
      res.status(200).json({ ok: true });
      return;
    }

    res.status(405).json({ ok: false, error: 'Method not allowed' });
  } catch (e) {
    res.status(500).json({ ok: false, error: 'Server error' });
  }
};
