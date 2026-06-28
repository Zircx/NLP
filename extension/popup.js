// Cek status server
fetch('http://127.0.0.1:8000/')
    .then(res => res.json())
    .then(data => {
        document.getElementById('statusServer').innerText = '🟢 Online';
        document.getElementById('statusServer').style.color = 'lightgreen';
    })
    .catch(err => {
        document.getElementById('statusServer').innerText = '🔴 Offline';
        document.getElementById('statusServer').style.color = 'red';
    });