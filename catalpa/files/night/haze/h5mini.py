#!/usr/bin/env python3
"""A very small reader for the parts of an HDF5 (netCDF-4) file needed here:
version-2 object headers found by scanning for their 'OHDR' mark, with their
dataspace, datatype, layout, filter and attribute messages.  Written because no
HDF5 library is installed and nothing downloaded may be executed.
Run with a python that has numpy, with -I.
"""
import struct, sys, zlib
import numpy as np


class H5:
    def __init__(self, path):
        self.b = open(path, 'rb').read()
        b = self.b
        assert b[:8] == b'\x89HDF\r\n\x1a\n'
        self.sbver = b[8]
        assert self.sbver in (0, 1, 2, 3), self.sbver
        if self.sbver >= 2:
            self.O = b[9]
            self.L = b[10]
        else:  # old superblock: sizes sit at bytes 13 and 14
            self.O = b[13]
            self.L = b[14]
        assert self.O == 8 and self.L == 8

    def u(self, off, n):
        return int.from_bytes(self.b[off:off + n], 'little')

    # ---- object headers
    def messages(self, off):
        b = self.b
        assert b[off:off + 4] == b'OHDR' and b[off + 4] == 2
        flags = b[off + 5]
        p = off + 6
        if flags & 0x20:
            p += 16
        if flags & 0x10:
            p += 4
        n = 1 << (flags & 3)
        size0 = self.u(p, n)
        p += n
        out = []
        blocks = [(p, p + size0)]
        while blocks:
            s, e = blocks.pop(0)
            q = s
            while q + 4 <= e:
                mtype = b[q]
                msize = self.u(q + 1, 2)
                mflags = b[q + 3]
                q += 4
                if flags & 0x04:
                    q += 2
                data = b[q:q + msize]
                q += msize
                if mtype == 0x10:
                    coff = int.from_bytes(data[:8], 'little')
                    clen = int.from_bytes(data[8:16], 'little')
                    assert b[coff:coff + 4] == b'OCHK', coff
                    blocks.append((coff + 4, coff + clen - 4))
                elif mtype != 0:
                    out.append((mtype, mflags, data))
        return out

    # ---- message decoders
    def dataspace(self, d):
        ver, rank, fl = d[0], d[1], d[2]
        p = 8 if ver == 1 else 4
        return tuple(int.from_bytes(d[p + 8 * i:p + 8 * i + 8], 'little') for i in range(rank))

    def datatype(self, d):
        cls = d[0] & 0x0F
        bits = d[1:4]
        size = int.from_bytes(d[4:8], 'little')
        info = {'class': cls, 'size': size}
        if cls == 0:
            info['np'] = ('>' if bits[0] & 1 else '<') + ('i' if bits[0] & 8 else 'u') + str(size)
        elif cls == 1:
            info['np'] = ('>' if bits[0] & 1 else '<') + 'f' + str(size)
        elif cls == 3:
            info['np'] = 'S' + str(size)
        elif cls == 9:
            info['vlen_string'] = (bits[0] & 0x0F) == 1
        return info

    def layout(self, d):
        ver, cls = d[0], d[1]
        if ver == 3 or ver == 4:
            if cls == 1:
                return {'class': 'contiguous', 'addr': int.from_bytes(d[2:10], 'little'),
                        'size': int.from_bytes(d[10:18], 'little')}
            if cls == 0:
                n = int.from_bytes(d[2:4], 'little')
                return {'class': 'compact', 'data': d[4:4 + n]}
            if cls == 2 and ver == 3:
                nd = d[2]
                addr = int.from_bytes(d[3:11], 'little')
                dims = [int.from_bytes(d[11 + 4 * i:15 + 4 * i], 'little') for i in range(nd)]
                return {'class': 'chunked3', 'btree': addr, 'chunk': dims}
            if cls == 2 and ver == 4:
                fl, nd, enc = d[2], d[3], d[4]
                dims = [int.from_bytes(d[5 + enc * i:5 + enc * (i + 1)], 'little') for i in range(nd)]
                p = 5 + enc * nd
                itype = d[p]
                return {'class': 'chunked4', 'flags': fl, 'chunk': dims, 'index_type': itype,
                        'rest': d[p + 1:]}
        return {'class': 'unknown', 'ver': ver, 'cls': cls}

    def filters(self, d):
        ver, nf = d[0], d[1]
        p = 8 if ver == 1 else 2
        out = []
        for _ in range(nf):
            fid = int.from_bytes(d[p:p + 2], 'little')
            p += 2
            if ver == 1 or fid >= 256:
                nlen = int.from_bytes(d[p:p + 2], 'little')
                p += 2
            else:
                nlen = 0
            p += 2
            ncd = int.from_bytes(d[p:p + 2], 'little')
            p += 2
            p += nlen if ver != 1 else (nlen + 7) // 8 * 8
            cd = [int.from_bytes(d[p + 4 * i:p + 4 * i + 4], 'little') for i in range(ncd)]
            p += 4 * ncd
            if ver == 1 and ncd % 2:
                p += 4
            out.append((fid, cd))
        return out

    def gheap(self, addr, index):
        b = self.b
        assert b[addr:addr + 4] == b'GCOL', addr
        size = self.u(addr + 8, 8)
        p = addr + 16
        while p < addr + size:
            idx = self.u(p, 2)
            osz = self.u(p + 8, 8)
            if idx == 0:
                break
            if idx == index:
                return b[p + 16:p + 16 + osz]
            p += 16 + (osz + 7) // 8 * 8
        return b''

    def attribute(self, d):
        ver = d[0]
        nsz = int.from_bytes(d[2:4], 'little')
        tsz = int.from_bytes(d[4:6], 'little')
        ssz = int.from_bytes(d[6:8], 'little')
        p = 8
        if ver == 3:
            p = 9
        pad = (lambda n: (n + 7) // 8 * 8) if ver == 1 else (lambda n: n)
        name = d[p:p + nsz].split(b'\0')[0].decode('utf8', 'replace')
        p += pad(nsz)
        dt = self.datatype(d[p:p + tsz])
        p += pad(tsz)
        shape = self.dataspace(d[p:p + ssz]) if ssz >= 4 else ()
        p += pad(ssz)
        raw = d[p:]
        n = int(np.prod(shape)) if shape else 1
        try:
            if 'np' in dt:
                a = np.frombuffer(raw[:n * dt['size']], dtype=dt['np'])
                if dt['class'] == 3:
                    val = [x.split(b'\0')[0].decode('utf8', 'replace') for x in a.tolist()]
                    val = val[0] if len(val) == 1 else val
                else:
                    val = a.tolist()
                    val = val[0] if len(val) == 1 else val
            elif dt.get('vlen_string'):
                val = []
                for i in range(n):
                    ln = int.from_bytes(raw[16 * i:16 * i + 4], 'little')
                    ad = int.from_bytes(raw[16 * i + 4:16 * i + 12], 'little')
                    ix = int.from_bytes(raw[16 * i + 12:16 * i + 16], 'little')
                    val.append(self.gheap(ad, ix)[:ln].decode('utf8', 'replace'))
                val = val[0] if len(val) == 1 else val
            else:
                val = '<class %d>' % dt['class']
        except Exception as e:  # keep going: this is a survey
            val = '<unreadable: %s>' % e
        return name, val

    def link(self, d):
        ver, fl = d[0], d[1]
        p = 2
        ltype = 0
        if fl & 0x08:
            ltype = d[p]
            p += 1
        if fl & 0x04:
            p += 8
        if fl & 0x10:
            p += 1
        n = 1 << (fl & 3)
        ln = int.from_bytes(d[p:p + n], 'little')
        p += n
        name = d[p:p + ln].decode('utf8', 'replace')
        p += ln
        addr = int.from_bytes(d[p:p + 8], 'little') if ltype == 0 else None
        return name, addr

    def objects(self):
        """Every version-2 object header in the file, by scanning for its mark."""
        out = []
        p = self.b.find(b'OHDR')
        while p >= 0:
            try:
                msgs = self.messages(p)
            except Exception as e:
                msgs = None
            if msgs is not None:
                o = {'addr': p, 'attrs': {}, 'links': [], 'other': []}
                for t, fl, d in msgs:
                    try:
                        if t == 1:
                            o['shape'] = self.dataspace(d)
                        elif t == 3:
                            o['dtype'] = self.datatype(d)
                        elif t == 8:
                            o['layout'] = self.layout(d)
                        elif t == 0x0B:
                            o['filters'] = self.filters(d)
                        elif t == 0x0C:
                            k, v = self.attribute(d)
                            o['attrs'][k] = v
                        elif t == 6:
                            o['links'].append(self.link(d))
                        else:
                            o['other'].append(t)
                    except Exception as e:
                        o['other'].append('err%d:%s' % (t, e))
                out.append(o)
            p = self.b.find(b'OHDR', p + 4)
        return out

    def read(self, o):
        lay = o['layout']
        shape = o['shape']
        dt = o['dtype']['np']
        n = int(np.prod(shape))
        if lay['class'] == 'contiguous':
            if o.get('filters'):
                raise ValueError('filtered contiguous')
            raw = self.b[lay['addr']:lay['addr'] + n * o['dtype']['size']]
            return np.frombuffer(raw, dtype=dt).reshape(shape)
        if lay['class'] == 'compact':
            return np.frombuffer(lay['data'][:n * o['dtype']['size']], dtype=dt).reshape(shape)
        if lay['class'] == 'chunked4' and lay['index_type'] == 1:
            r = lay['rest']
            if lay['flags'] & 2:
                csz = int.from_bytes(r[0:8], 'little')
                addr = int.from_bytes(r[12:20], 'little')
                raw = self.b[addr:addr + csz]
                for fid, cd in reversed(o.get('filters', [])):
                    if fid == 3:
                        raw = raw[:-4]
                    elif fid == 1:
                        raw = zlib.decompress(raw)
                    elif fid == 2:
                        es = cd[0]
                        a = np.frombuffer(raw, dtype='u1').reshape(es, -1).T
                        raw = a.tobytes()
                    else:
                        raise ValueError('filter %d' % fid)
            else:
                addr = int.from_bytes(r[0:8], 'little')
                raw = self.b[addr:addr + n * o['dtype']['size']]
            return np.frombuffer(raw[:n * o['dtype']['size']], dtype=dt).reshape(shape)
        raise ValueError('layout not handled: %r' % (lay,))


if __name__ == '__main__':
    h = H5(sys.argv[1])
    for o in h.objects():
        print('--- object at', o['addr'], 'shape', o.get('shape'), 'dtype', o.get('dtype'),
              'layout', {k: (v if k != 'data' else '<%d bytes>' % len(v)) for k, v in o.get('layout', {}).items()} if o.get('layout') else None,
              'filters', o.get('filters'))
        for k, v in o['attrs'].items():
            s = repr(v)
            print('     @%s = %s' % (k, s if len(s) < 700 else s[:700] + '...'))
        if o['links']:
            print('     links:', o['links'])
        if o['other']:
            print('     other messages:', o['other'])
