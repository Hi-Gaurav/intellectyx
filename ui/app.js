async function analyze() {
    const text = document.getElementById("inputText").value.trim();
    if (!text) return;

    const btn = document.getElementById("analyzeBtn");
    const results = document.getElementById("results");
    const loading = document.getElementById("loading");
    const error = document.getElementById("error");

    btn.disabled = true;
    results.classList.add("hidden");
    error.classList.add("hidden");
    loading.classList.remove("hidden");

    try {
        const res = await fetch("/analyze", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ text }),
        });

        if (!res.ok) throw new Error("Server error");

        const data = await res.json();

        document.getElementById("summary").textContent = data.summary;

        const badge = document.getElementById("sentimentBadge");
        badge.textContent = data.sentiment;
        badge.className = `badge ${data.sentiment}`;

        const list = document.getElementById("highlights");
        list.innerHTML = data.highlights
            .map((h) => `<li>${h.emoji} ${h.sentence}</li>`)
            .join("");

        results.classList.remove("hidden");
    } catch (e) {
        error.textContent = "Something went wrong. Make sure the server is running.";
        error.classList.remove("hidden");
    } finally {
        loading.classList.add("hidden");
        btn.disabled = false;
    }
}
