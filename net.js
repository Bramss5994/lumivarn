// WebSocket minimal entre la fenêtre du jeu et son moteur, sans aucune dépendance
import crypto from 'crypto';
export function accept(req, socket, onMsg, onClose) {
  const k = req.headers['sec-websocket-key']; if (!k) return socket.destroy();
  socket.write('HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Accept: ' + crypto.createHash('sha1').update(k + '258EAFA5-E914-47DA-95CA-C5AB0DC85B11').digest('base64') + '\r\n\r\n');
  socket.setNoDelay(true); let buf = Buffer.alloc(0), closed = false, last = Date.now(), parts = [];
  const frame = (op, p) => { const n = p.length, h = n < 126 ? Buffer.from([128 | op, n]) : n < 65536 ? Buffer.from([128 | op, 126, n >> 8, n & 255]) : (() => { const b = Buffer.alloc(10); b[0] = 128 | op; b[1] = 127; b.writeBigUInt64BE(BigInt(n), 2); return b; })(); if (!closed && !socket.destroyed) socket.write(Buffer.concat([h, p])); };
  const close = () => { if (closed) return; closed = true; clearInterval(t); socket.destroy(); onClose(); };
  const t = setInterval(() => { if (Date.now() - last > 45000) close(); else frame(9, Buffer.alloc(0)); }, 15000);
  socket.on('data', d => {
    buf = Buffer.concat([buf, d]); last = Date.now(); if (buf.length > 200000) return close();
    while (buf.length >= 2) {
      const fin = buf[0] & 128, op = buf[0] & 15, masked = buf[1] & 128; let n = buf[1] & 127, o = 2;
      if (n === 126) { if (buf.length < 4) return; n = buf.readUInt16BE(2); o = 4; } else if (n === 127) return close();
      if (!masked) return close(); if (buf.length < o + 4 + n) return;
      const m = buf.subarray(o, o + 4), p = Buffer.from(buf.subarray(o + 4, o + 4 + n)); for (let i = 0; i < n; i++) p[i] ^= m[i & 3]; buf = buf.subarray(o + 4 + n);
      if (op === 8) return close(); if (op === 9) { frame(10, p); continue; } if (op === 10) continue;
      parts.push(p); if (parts.reduce((a, b) => a + b.length, 0) > 65536) return close();
      if (fin) { const s = Buffer.concat(parts).toString('utf8'); parts = []; let j = null; try { j = JSON.parse(s); } catch { return close(); } if (j && typeof j === 'object') onMsg(j); if (closed) return; }
    }
  });
  socket.on('close', close); socket.on('error', close);
  return { send: o => frame(1, Buffer.from(JSON.stringify(o))), close };
}
