fetch('/get_history_data').then(r=>r.json()).then(data=>{
    let html = '<h3>दूध विक्री</h3><table border="1"><tr><th>तारीख</th><th>वेळ</th><th>लिटर</th><th>दर</th><th>एकूण</th></tr>';
    data.milk.forEach(m => { html += `<tr><td>${m.date}</td><td>${m.slot}</td><td>${m.liters}</td><td>${m.price}</td><td>${m.total}</td></tr>`; });
    html += '</table><h3>खाद्य खरेदी</h3><table border="1"><tr><th>तारीख</th><th>सरकी(kg)</th><th>खापरी(kg)</th><th>मका(kg)</th><th>हरबरा(kg)</th><th>एकूण खर्च</th></tr>';
    data.feed.forEach(f => { html += `<tr><td>${f.date}</td><td>${f.sarki_kg}</td><td>${f.khapari_kg}</td><td>${f.maka_kg}</td><td>${f.harbhara_kg}</td><td>${f.total_cost}</td></tr>`; });
    html += '</table>';
    document.getElementById('historyData').innerHTML = html;
});
document.getElementById('deleteAllBtn').onclick = () => fetch('/delete_history',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({type:'all'})}).then(()=>location.reload());
document.getElementById('deleteDateBtn').onclick = () => {
    let date = document.getElementById('deleteDate').value;
    if(date) fetch('/delete_history',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({type:'date',date:date})}).then(()=>location.reload());
};