const form = document.getElementById("awareness-form");
const result = document.getElementById("result");
const message = document.getElementById("message");
const flags = document.getElementById("flags");

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value;

    if (!email || !password) {
        alert("Enter fake demo values in both fields.");
        return;
    }

    const response = await fetch("/api/awareness-check", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ email, password })
    });

    const data = await response.json();
    message.textContent = `${data.message} Email preview: ${data.email_preview}`;
    flags.innerHTML = "";

    for (const flag of data.red_flags) {
        const item = document.createElement("li");
        item.textContent = flag;
        flags.appendChild(item);
    }

    result.classList.remove("hidden");
    form.reset();
});
