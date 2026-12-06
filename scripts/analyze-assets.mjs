import sharp from 'sharp';

const files = JSON.parse(await new Promise((resolve, reject) => {
  let input = '';
  process.stdin.setEncoding('utf8');
  process.stdin.on('data', (chunk) => input += chunk);
  process.stdin.on('end', () => resolve(input));
  process.stdin.on('error', reject);
}));

const records = await Promise.all(files.map(async (path) => {
  const name = path.split('/').at(-1).replace(/\.[^.]+$/, '').replace(/\s*\(\d+\)$/, '');
  const lower = path.toLowerCase();
  const category = lower.includes('/duetone/') ? 'duotone pixel icon' : lower.includes('/light/') ? 'light pixel icon' : lower.includes('creator') ? 'creator / brand graphic' : 'pixel graphic';
  const placement = /header\.png$/i.test(path) ? 'brand header or hero' : /favicon/i.test(path) ? 'favicon' : /sprites/i.test(path) || /png\//i.test(path) ? 'small interface details and inline iconography' : 'decorative/editorial accent';
  let colors = [];
  try {
    const { data, info } = await sharp(path).resize(24, 24, { fit: 'inside' }).ensureAlpha().raw().toBuffer({ resolveWithObject: true });
    const counts = new Map();
    for (let i = 0; i < data.length; i += info.channels) {
      if (data[i + 3] < 48) continue;
      const rgb = [data[i], data[i + 1], data[i + 2]].map((n) => Math.min(255, Math.round(n / 16) * 16));
      const key = rgb.map((n) => n.toString(16).padStart(2, '0')).join('');
      counts.set(key, (counts.get(key) || 0) + 1);
    }
    colors = [...counts].sort((a, b) => b[1] - a[1]).slice(0, 4).map(([color]) => `#${color}`);
  } catch {}
  return { path, subject: name.replace(/[-_]+/g, ' '), category, recommendedPlacement: placement, dominantColors: colors };
}));
process.stdout.write(JSON.stringify(records));
