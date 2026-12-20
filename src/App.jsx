import React, { useEffect, useState } from 'react'

const kutu = { maxWidth: 760, margin: '40px auto', fontFamily: 'Georgia, serif', color: '#2b2520', lineHeight: 1.5, padding: '0 16px' }

export default function App() {
  const [ozet, setOzet] = useState(null)
  const [tohum, setTohum] = useState(1211)
  const [hata, setHata] = useState('')

  useEffect(() => {
    setHata('')
    fetch(`/api/dunya/ozet?tohum=${tohum}&gun=60`).then(r => r.json()).then(setOzet).catch(() => setHata('Sunucuya ulaşılamadı.'))
  }, [tohum])

  return (
    <div style={kutu}>
      <h1>Çağ 1204–1304</h1>
      <p>Kayseri, Temmuz 1211. Yeni çekirdek yapım aşamasında (dilim 3: piyasa ve sınırlı dış dünya; ayrıntı depodaki MIMARI.md).
        Oynanabilir prototip: <a href="/prototip">/prototip</a></p>
      <label>Tohum <input type="number" value={tohum} onChange={e => setTohum(+e.target.value)} /></label>
      {hata && <p style={{ color: '#a33' }}>{hata}</p>}
      {ozet && (
        <div>
          <p>60 gün sonra · iz <code>{ozet.iz}</code> · para sapması <b>{ozet.sapma_pul} pul</b> · aç hane {ozet.aclik_hane} · haksız açlık {ozet.haksiz_aclik}</p>
          <table style={{ width: '100%', borderCollapse: 'collapse' }}>
            <thead><tr><th align="left">Hane</th><th align="left">Tür</th><th align="right">Kese (G)</th></tr></thead>
            <tbody>{ozet.haneler.map(h => (
              <tr key={h.ad} style={{ borderTop: '1px solid #ddd' }}><td>{h.ad}</td><td>{h.tur}</td><td align="right">{h.kese_G.toFixed(2)}</td></tr>
            ))}</tbody>
          </table>
        </div>
      )}
    </div>
  )
}
