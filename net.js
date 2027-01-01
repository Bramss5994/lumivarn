// WebSocket minimal et ouverture de port UPnP, sans aucune dépendance
import crypto from 'crypto'; import dgram from 'dgram'; import http from 'http'; import os from 'os';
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
export const lanIPs = () => Object.values(os.networkInterfaces()).flat().filter(i => i.family === 'IPv4' && !i.internal).map(i => i.address);
const get = (url, opt = {}, body) => new Promise((ok, ko) => { const r = http.request(url, { timeout: 4000, ...opt }, s => { let d = ''; s.on('data', c => { d += c; if (d.length > 300000) r.destroy(); }); s.on('end', () => s.statusCode < 400 ? ok(d) : ko(new Error('HTTP ' + s.statusCode + ' ' + (d.match(/<errorDescription>(.*?)</) || [])[1]))); }); r.on('error', ko); r.on('timeout', () => r.destroy(new Error('délai dépassé'))); if (body) r.write(body); r.end(); });
export async function gateway() {
  const loc = await new Promise((ok, ko) => { const s = dgram.createSocket('udp4'), t = setTimeout(() => { s.close(); ko(new Error("la box ne répond pas (l'option UPnP est sans doute désactivée)")); }, 4000); s.on('error', e => { clearTimeout(t); s.close(); ko(e); }); s.on('message', (m, from) => { const l = /location:\s*(\S+)/i.exec(m.toString()); if (!l) return; let u; try { u = new URL(l[1]); } catch { return; } if (u.protocol !== 'http:' || u.hostname !== from.address) return; clearTimeout(t); s.close(); ok(u.href); }); for (const st of ['urn:schemas-upnp-org:device:InternetGatewayDevice:1', 'urn:schemas-upnp-org:service:WANIPConnection:1']) s.send(`M-SEARCH * HTTP/1.1\r\nHOST: 239.255.255.250:1900\r\nMAN: "ssdp:discover"\r\nMX: 2\r\nST: ${st}\r\n\r\n`, 1900, '239.255.255.250'); });
  return fromDescription(loc);
}
export async function fromDescription(loc) {
  const xml = await get(loc), m = [...xml.matchAll(/<service>([\s\S]*?)<\/service>/g)].map(x => x[1]).find(s => /WAN(IP|PPP)Connection/.test(s)); if (!m) throw new Error('box non compatible');
  const type = /<serviceType>(.*?)</.exec(m)[1].trim(), ctl = new URL(/<controlURL>(.*?)</.exec(m)[1].trim(), loc);
  const call = (a, args) => { const b = `<?xml version="1.0"?><s:Envelope xmlns:s="http://schemas.xmlsoap.org/soap/envelope/" s:encodingStyle="http://schemas.xmlsoap.org/soap/encoding/"><s:Body><u:${a} xmlns:u="${type}">${Object.entries(args).map(([k, v]) => `<${k}>${v}</${k}>`).join('')}</u:${a}></s:Body></s:Envelope>`; return get(ctl, { method: 'POST', headers: { 'Content-Type': 'text/xml; charset="utf-8"', SOAPAction: `"${type}#${a}"`, 'Content-Length': Buffer.byteLength(b) } }, b); };
  return {
    async open(port, ip) { await call('AddPortMapping', { NewRemoteHost: '', NewExternalPort: port, NewProtocol: 'TCP', NewInternalPort: port, NewInternalClient: ip, NewEnabled: 1, NewPortMappingDescription: 'Lumivarn', NewLeaseDuration: 0 }); return (/<NewExternalIPAddress>(.*?)</.exec(await call('GetExternalIPAddress', {})) || [])[1]; },
    close: port => call('DeletePortMapping', { NewRemoteHost: '', NewExternalPort: port, NewProtocol: 'TCP' }), host: new URL(loc).hostname,
  };
}
