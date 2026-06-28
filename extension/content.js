// Tunggu komentar muncul di halaman
const BASE_URL = 'http://127.0.0.1:8000';

// Warna per label
const WARNA = {
    judi : 'rgba(255, 0, 0, 0.15)',
    ragu : 'rgba(255, 165, 0, 0.15)',
    aman : 'rgba(0, 255, 0, 0.05)'
};

const BADGE = {
    judi : '🔴 Judi Online',
    ragu : '🟡 Sepertinya Judi',
    aman : '🟢 Aman'
};

// Set untuk track komentar yang sudah dicek
const sudahDicek = new Set();

async function cekKomentar(elKomentar) {
    const teks = elKomentar.innerText.trim();

    // Skip kalau kosong atau sudah dicek
    if (!teks || sudahDicek.has(teks)) return;
    sudahDicek.add(teks);

    try {
        const response = await fetch(`${BASE_URL}/predict`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ komentar: teks })
        });

        const hasil = await response.json();

        // Ambil parent container komentar
        const container = elKomentar.closest('ytd-comment-thread-renderer') 
                       || elKomentar.closest('#comment');

        if (container) {
            // Kasih warna background
            container.style.backgroundColor = WARNA[hasil.label];
            container.style.borderLeft      = `4px solid ${hasil.label === 'judi' ? 'red' : hasil.label === 'ragu' ? 'orange' : 'green'}`;
            container.style.borderRadius    = '4px';
            container.style.marginBottom    = '4px';

            // Hapus badge lama kalau ada
            const badgeLama = container.querySelector('.ainya-badge');
            if (badgeLama) badgeLama.remove();

            // Tambahkan badge baru
            if (hasil.label !== 'aman') {
                const badge = document.createElement('div');
                badge.className   = 'ainya-badge';
                badge.innerText   = `${BADGE[hasil.label]} (${hasil.confidence}%)`;
                badge.style.cssText = `
                    font-size: 11px;
                    font-weight: bold;
                    color: ${hasil.label === 'judi' ? 'red' : 'orange'};
                    padding: 2px 8px;
                    margin-top: 4px;
                `;
                container.appendChild(badge);
            }
        }
    } catch (err) {
        console.error('AINYA Error:', err);
    }
}

// Pantau komentar baru yang muncul
const observer = new MutationObserver((mutations) => {
    mutations.forEach((mutation) => {
        mutation.addedNodes.forEach((node) => {
            if (node.nodeType !== 1) return;

            // Cari elemen komentar
            const komentar = node.querySelectorAll('#content-text');
            komentar.forEach(el => cekKomentar(el));

            // Kalau node itu sendiri adalah komentar
            if (node.id === 'content-text') {
                cekKomentar(node);
            }
        });
    });
});

observer.observe(document.body, {
    childList: true,
    subtree  : true
});

console.log('✅ AINYA Extension aktif!');