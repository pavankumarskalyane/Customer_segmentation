document.getElementById("predictForm").addEventListener("submit", async function(e) {
    e.preventDefault();

    let features = document.getElementById("features").value.split(",").map(Number);

    let response = await fetch("http://127.0.0.1:8000/predict", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({features: features})
    });

    let result = await response.json();
    document.getElementById("result").innerText = "Predicted Cluster: " + result.cluster;
});
