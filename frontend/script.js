function send() {
  let msg = document.getElementById("msg").value;

  fetch("http://127.0.0.1:5000/chat", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({message: msg})
  })
  .then(res => res.json())
  .then(data => {
    document.getElementById("chat").innerText += "\nBot: " + data.reply;
  });
}