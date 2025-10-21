let crimeData = [];
let chartInstance = null;

// Detect column mapping dynamically from CSV headers
function detectColumns(header) {
    const columnMap = {};
    const lowerHeader = header.map(h => h.toLowerCase().trim());

    columnMap.date = lowerHeader.findIndex(h => h.includes("date") || h.includes("time"));
    columnMap.crime_type = lowerHeader.findIndex(h => h.includes("crime") || h.includes("type"));
    columnMap.location = lowerHeader.findIndex(h => h.includes("location") || h.includes("area") || h.includes("place"));
    columnMap.severity = lowerHeader.findIndex(h => h.includes("severity") || h.includes("level"));
    columnMap.victim_age = lowerHeader.findIndex(h => h.includes("age") || h.includes("victim"));

    return columnMap;
}

// Normalize records dynamically based on available columns
function normalizeRecordDynamic(record, header, columnMap) {
    return {
        date: columnMap.date !== -1 ? new Date(record[header[columnMap.date]]) : null,
        crime_type: columnMap.crime_type !== -1 ? record[header[columnMap.crime_type]] || "Unknown" : "Unknown",
        location: columnMap.location !== -1 ? record[header[columnMap.location]] || "Unknown" : "Unknown",
        severity: columnMap.severity !== -1 ? parseInt(record[header[columnMap.severity]]) || 1 : 1,
        victim_age: columnMap.victim_age !== -1 ? parseInt(record[header[columnMap.victim_age]]) || null : null
    };
}

// Process uploaded CSV file
function processUploadedFile(file) {
    showLoading(true);

    Papa.parse(file, {
        header: true,
        skipEmptyLines: true,
        complete: function (results) {
            const header = results.meta.fields;
            const columnMap = detectColumns(header);
            const validated = [];

            results.data.forEach(row => {
                const normalized = normalizeRecordDynamic(row, header, columnMap);
                validated.push(normalized);
            });

            crimeData = [];
            crimeData.push(...validated);

            if (crimeData.length > 0) {
                processCrimeData();
                updateVisualization();
                generatePredictions();
            } else {
                alert("No valid data found in CSV.");
            }

            showLoading(false);
        },
        error: function (err) {
            console.error("Error parsing CSV:", err);
            alert("Failed to parse file.");
            showLoading(false);
        }
    });
}

// Process data for charts & analytics
function processCrimeData() {
    console.log(`Loaded ${crimeData.length} crime records`);
}

// Update chart visualization dynamically
function updateVisualization() {
    destroyChartIfExists();

    if (!crimeData.length) return;

    // Count crimes by type
    const crimeCounts = {};
    crimeData.forEach(r => {
        crimeCounts[r.crime_type] = (crimeCounts[r.crime_type] || 0) + 1;
    });

    const ctx = document.getElementById("crimeChart").getContext("2d");
    chartInstance = new Chart(ctx, {
        type: "bar",
        data: {
            labels: Object.keys(crimeCounts),
            datasets: [{
                label: "Crime Counts",
                data: Object.values(crimeCounts),
                backgroundColor: "rgba(255, 99, 132, 0.6)"
            }]
        },
        options: {
            responsive: true,
            plugins: { legend: { display: false } },
            scales: { y: { beginAtZero: true } }
        }
    });
}

// Generate predictions & risk assessment
function generatePredictions() {
    const totalRecords = crimeData.length;
    const avgSeverity = crimeData.reduce((sum, r) => sum + (r.severity || 0), 0) / totalRecords;

    const riskScore = ((totalRecords / 20) + (avgSeverity * 5)).toFixed(2);

    const predictionBox = document.getElementById("predictionResults");
    predictionBox.innerHTML = `
        <h3>Predictions & Risk Assessment</h3>
        <p><strong>Total Records:</strong> ${totalRecords}</p>
        <p><strong>Average Severity:</strong> ${avgSeverity.toFixed(2)}</p>
        <p><strong>Overall Risk Score:</strong> ${riskScore}</p>
    `;
}

// Destroy old chart if exists
function destroyChartIfExists() {
    if (chartInstance) {
        chartInstance.destroy();
        chartInstance = null;
    }
}

// Show loading spinner
function showLoading(show) {
    document.getElementById("loadingSpinner").style.display = show ? "block" : "none";
}

// File input listener
document.getElementById("fileInput").addEventListener("change", function (event) {
    const file = event.target.files[0];
    if (file) {
        processUploadedFile(file);
    }
});

// Example keyboard shortcuts (optional)
document.addEventListener("keydown", function (e) {
    if (e.ctrlKey && e.key === "u") {
        alert("Shortcut: Upload a CSV file using the file input!");
    }
});
