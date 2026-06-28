async function analyze() {
    const text = document.getElementById("inputText").value;

    if (text.trim() === "") {
        alert("Please enter some text!");
        return;
    }

    document.getElementById("resultText").innerText = "Analyzing...";
    document.getElementById("confidenceText").innerText = "";
    document.getElementById("modelText").innerText = "";
    document.getElementById("timeText").innerText = "";

    const response = await fetch("/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ text: text })
    });

    const data = await response.json();

    if (data.result === "Hate Speech") {
        document.getElementById("resultText").innerText = "🔴 Hate Speech Detected!";
        document.getElementById("resultText").style.color = "#f85149";
    } else {
        document.getElementById("resultText").innerText = "🟢 Normal Text";
        document.getElementById("resultText").style.color = "#3fb950";
    }

    document.getElementById("confidenceText").innerText =
        "Confidence: " + data.confidence + "%";
    document.getElementById("modelText").innerText =
        "Model: " + data.model;
    document.getElementById("timeText").innerText =
        "Processing Time: " + data.processing_time + " ms";
}