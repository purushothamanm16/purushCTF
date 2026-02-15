function revealHint(n) {
  document.getElementById("hint" + n).classList.remove("hidden");
}

async function submitFlag() {
  const flag = document.getElementById("flag").value;
  const res = await fetch("http://localhost:8000/submit", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ flag })
  });

  const data = await res.json();
  document.getElementById("result").innerText = data.message;
}