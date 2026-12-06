# -*- coding: utf-8 -*-
"""Stay Predict — dashboard Streamlit Kelompok 9 (Pengantar Sains Data STA1381, IPB University).

Dashboard ditampilkan PERSIS seperti file HTML: seluruh halaman (sidebar navy, topbar,
7 halaman lengkap dengan chart & filter interaktif) di-embed UTUH sebagai satu komponen
HTML — FULL_HTML dari dashboard_assets.py — bukan dirakit ulang dari widget Streamlit,
sehingga tampilannya 100% identik dengan dashboard_staypredict_final.html.

Tinggi iframe = tinggi layar browser (100vh) dan scroll terjadi DI DALAM dashboard —
persis seperti membuka file HTML langsung di browser; topbar (pill + logo IPB)
sticky, tetap terlihat saat di-scroll. Dua koreksi kecil dari skrip yang ditanam
memastikan ukuran terukur benar (naik MAUPUN turun saat ganti halaman) dan halaman
pendek tetap memenuhi layar. Saat menu diklik, dashboard kembali ke atas.

Mengedit isi/tampilan: ubah FULL_HTML di dashboard_assets.py (cari teks dengan Ctrl+F),
lalu jalankan ulang aplikasi ini. Tidak ada bagian tampilan yang dirakit di app.py.

Jalankan:
    streamlit run app.py
"""
import streamlit as st

from dashboard_assets import FULL_HTML

st.set_page_config(page_title="Stay Predict · Dashboard Penginapan", page_icon="🏠",
                   layout="wide", initial_sidebar_state="collapsed")

# ── kerangka Streamlit disembunyikan seluruhnya; dashboard tampil apa adanya ──
st.markdown(
    """
    <style>
      header[data-testid="stHeader"], footer[data-testid="stFooter"],
      [data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"],
      [data-testid="stToolbar"], [data-testid="stToolbarActions"],
      [data-testid="stAppDeployButton"], [data-testid="stDecoration"],
      [data-testid="stStatusWidget"], [data-testid="stToast"],
      [data-testid="stBottom"], [data-testid="stBottomBlockContainer"],
      .stMarkdown{display: none !important}

      [data-testid="stAppViewContainer"], section[data-testid="stMain"],
      section[data-testid="stMain"] > div, [data-testid="stMainBlockContainer"],
      [data-testid="stAppViewBlockContainer"], .block-container,
      [data-testid="stVerticalBlock"], [data-testid="element-container"]{
        background: #F6FAFF !important; padding: 0 !important; margin: 0 !important;
        max-width: none !important; gap: 0 !important}

      /* topbar dashboard FROZEN: iframe setinggi layar dengan scroll di dalamnya,
         sehingga .topbar{position:sticky} bawaan dashboard bekerja seperti file HTML */
      iframe{height:100vh !important; overflow:auto !important}
      [data-testid="element-container"]{height:100vh !important; overflow:hidden !important}
    </style>
    """,
    unsafe_allow_html=True)

# ── skrip kecil yang ditanam di dalam dashboard (tidak mengubah tampilan) ──
# 1) html tingginya "auto": ukuran yang dilaporkan Streamlit = tinggi konten
#    sebenarnya (tanpa ini, html{height:100%} "mengunci" ukuran ke tinggi iframe
#    sebelumnya sehingga tinggi hanya bisa membesar, tidak pernah menyusut).
# 2) min-height <html> = tinggi jendela browser: halaman pendek tetap memenuhi
#    layar persis seperti membuka file HTML langsung.
# 3) menu navigasi diklik → halaman kembali ke atas (perilaku file HTML asli).
FIT_JS = """
<script>
(function(){
  // netralkan height/min-height berbasis 100%/100vh di dalam iframe: di iframe,
  // 100vh = tinggi iframe saat ini, sehingga main{min-height:100vh} membuat
  // dashboard "terkunci" tinggi dan tidak pernah menyusut saat ganti halaman.
  var st = document.createElement('style');
  st.textContent = 'html,body,main.main,div.content{height:auto !important;min-height:0 !important}';
  document.head.appendChild(st);
  // di dalam iframe, documentElement.scrollHeight/offsetHeight = max(konten,
  // tinggi iframe itu sendiri) sehingga ukuran tidak pernah bisa menyusut.
  // Arahkan keduanya ke tinggi body agar Streamlit mengukur konten sebenarnya.
  try{
    var de = document.documentElement;
    var bodyH = function(){ return Math.ceil(document.body.getBoundingClientRect().height); };
    Object.defineProperty(de, 'scrollHeight', {configurable:true, get: bodyH});
    Object.defineProperty(de, 'offsetHeight', {configurable:true, get: bodyH});
  }catch(e){}
  function syncMin(){
    try{ document.documentElement.style.minHeight = (window.parent.innerHeight||0) + 'px'; }catch(e){}
  }
  try{ window.parent.addEventListener('resize', syncMin); }catch(e){}
  syncMin();
  document.addEventListener('click', function(e){
    var t = e.target && e.target.closest ? e.target.closest('.menu-item') : null;
    if (t){ setTimeout(function(){
      try{ window.scrollTo({top:0, behavior:'smooth'}); }catch(err){}
      try{ window.parent.scrollTo({top:0, behavior:'smooth'}); }catch(err){}
      syncMin();
    }, 60); }
  }, true);
})();
</script>
"""
HTML_EMBED = (FULL_HTML.replace("</body>", FIT_JS + "</body>", 1)
              if "</body>" in FULL_HTML else FULL_HTML + FIT_JS)

# tinggi iframe = tinggi konten halaman aktif (diukur otomatis oleh Streamlit)
st.iframe(HTML_EMBED, height="content")
