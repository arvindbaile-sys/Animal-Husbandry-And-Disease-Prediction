fetch('/get_history_data')
  .then(res => res.json())
  .then(data => {
    // selected_animals हे HTML मधील hidden JSON मधून घ्या
    let selectedAnimals = [];
    const animalScript = document.getElementById('selectedAnimalsData');
    if (animalScript) {
        selectedAnimals = JSON.parse(animalScript.textContent);
    }
    if (!selectedAnimals || selectedAnimals.length === 0) {
        // काहीही निवडले नसेल तर सर्व canvas लपवा
        document.querySelectorAll('.per-animal-chart').forEach(el => el.style.display = 'none');
        return;
    }

    // शेवटच्या 7 दिवसांच्या तारखा मिळवा
    function getLast7Days() {
        let dates = [];
        for (let i = 6; i >= 0; i--) {
            let d = new Date();
            d.setDate(d.getDate() - i);
            dates.push(d.toISOString().slice(0, 10));
        }
        return dates;
    }
    const weeklyDates = getLast7Days();

    // प्रत्येक निवडलेल्या जनावरासाठी चार्ट तयार करा
    for (let animal of selectedAnimals) {
        // त्या जनावरासाठी दूध आणि खाद्य नोंदी फिल्टर करा
        let milkRecords = data.milk.filter(m => m.animal === animal);
        let feedRecords = data.feed.filter(f => f.animal === animal);

        let milkMap = {}, feedMap = {};
        milkRecords.forEach(m => { milkMap[m.date] = (milkMap[m.date] || 0) + m.total; });
        feedRecords.forEach(f => { feedMap[f.date] = (feedMap[f.date] || 0) + f.total_cost; });

        let weeklyMilk = weeklyDates.map(d => milkMap[d] || 0);
        let weeklyFeed = weeklyDates.map(d => feedMap[d] || 0);

        const canvas = document.getElementById(`chart-${animal}`);
        if (!canvas) continue;

        const ctx = canvas.getContext('2d');
        new Chart(ctx, {
            type: 'bar',
            data: {
                labels: weeklyDates,
                datasets: [
                    { label: 'दूध उत्पन्न (₹)', data: weeklyMilk, backgroundColor: '#2d6a4f', borderRadius: 8 },
                    { label: 'खाद्य खर्च (₹)', data: weeklyFeed, backgroundColor: '#d32f2f', borderRadius: 8 }
                ]
            },
            options: {
                responsive: true,
                maintainAspectRatio: true,
                plugins: {
                    legend: { position: 'top', labels: { font: { size: 11 } } },
                    tooltip: { callbacks: { label: (tooltipItem) => `₹${tooltipItem.raw}` } }
                },
                scales: {
                    y: { beginAtZero: true, title: { display: true, text: 'रुपये (₹)', font: { size: 10 } } },
                    x: { ticks: { font: { size: 9 } } }
                }
            }
        });

        // नफा / तोटा गणना (शेवटच्या 7 दिवसांसाठी)
        let totalIncome = weeklyMilk.reduce((a,b) => a+b, 0);
        let totalExpense = weeklyFeed.reduce((a,b) => a+b, 0);
        let profit = totalIncome - totalExpense;
        let percent = totalExpense ? (profit / totalExpense) * 100 : (totalIncome > 0 ? 100 : 0);
        let profitText = profit >= 0 ? '✅ नफा' : '❌ तोटा';
        let profitDiv = document.getElementById(`profit-${animal}`);
        if (profitDiv) {
            profitDiv.innerHTML = `${profitText} ₹${Math.abs(profit).toFixed(2)} (${percent.toFixed(1)}%)`;
        }
    }
  })
  .catch(err => {
    console.error("Error loading chart data:", err);
    document.querySelectorAll('.per-animal-chart').forEach(el => {
        el.innerHTML = '<p style="color:red;">डेटा लोड करताना त्रुटी</p>';
    });
  });