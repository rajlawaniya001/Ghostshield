document.addEventListener("DOMContentLoaded", () => {
    const statusOutput = document.getElementById("statusOutput");
    const consoleDiv = document.getElementById("console");
    const ipDisplay = document.getElementById("ipDisplay");

    // Function to type messages in console
    function typeConsole(text, delay = 30) {
        let i = 0;
        const interval = setInterval(() => {
            consoleDiv.textContent += text[i];
            i++;
            if (i >= text.length) clearInterval(interval);
            consoleDiv.scrollTop = consoleDiv.scrollHeight; // auto scroll
        }, delay);
    }

    // Initial welcome message
    typeConsole("Welcome to GhostShield 2.0...\nInitializing modules...\n");

    // Fake IP animation
    function fakeIpAnimation() {
        let ip = [];
        for (let i = 0; i < 4; i++) ip.push(Math.floor(Math.random() * 255));
        ipDisplay.textContent = ip.join('.');
    }
    setInterval(fakeIpAnimation, 1000);

    // Update status function
    async function updateStatus() {
        try {
            const res = await fetch("/api/status");
            const data = await res.json();
            statusOutput.textContent = JSON.stringify(data, null, 2);
        } catch (err) {
            statusOutput.textContent = "Error fetching status!";
        }
    }
    updateStatus();

    // Button click handlers with console messages
    const macBtn = document.getElementById("macBtn");
    const dnsBtn = document.getElementById("dnsBtn");
    const logsBtn = document.getElementById("logsBtn");
    const identityBtn = document.getElementById("identityBtn");
    const torStartBtn = document.getElementById("torStartBtn");
    const torStopBtn = document.getElementById("torStopBtn");

    macBtn.addEventListener("click", async () => {
        typeConsole("Randomizing MAC address...\n");
        const res = await fetch("/api/mac", { method: "POST" });
        const data = await res.json();
        statusOutput.textContent = JSON.stringify(data, null, 2);
        typeConsole("MAC randomized successfully!\n");
    });

    dnsBtn.addEventListener("click", async () => {
        typeConsole("Securing DNS...\n");
        const res = await fetch("/api/dns", { method: "POST" });
        const data = await res.json();
        statusOutput.textContent = JSON.stringify(data, null, 2);
        typeConsole("DNS updated!\n");
    });

    logsBtn.addEventListener("click", async () => {
        typeConsole("Cleaning logs...\n");
        const res = await fetch("/api/logs", { method: "POST" });
        const data = await res.json();
        statusOutput.textContent = JSON.stringify(data, null, 2);
        typeConsole("Logs cleaned!\n");
    });

    identityBtn.addEventListener("click", async () => {
        typeConsole("Randomizing hostname...\n");
        const res = await fetch("/api/identity", { method: "POST" });
        const data = await res.json();
        statusOutput.textContent = JSON.stringify(data, null, 2);
        typeConsole("Hostname randomized!\n");
    });

    torStartBtn.addEventListener("click", async () => {
        typeConsole("Starting Tor service...\n");
        const res = await fetch("/api/tor/start", { method: "POST" });
        const data = await res.json();
        statusOutput.textContent = JSON.stringify(data, null, 2);
        typeConsole("Tor started!\n");
    });

    torStopBtn.addEventListener("click", async () => {
        typeConsole("Stopping Tor service...\n");
        const res = await fetch("/api/tor/stop", { method: "POST" });
        const data = await res.json();
        statusOutput.textContent = JSON.stringify(data, null, 2);
        typeConsole("Tor stopped!\n");
    });

    // Refresh status every 10 seconds
    setInterval(updateStatus, 10000);
});
