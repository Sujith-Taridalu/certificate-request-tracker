const API_BASE = "http://127.0.0.1:5001";

const loadButton = document.getElementById("loadBtn");
const requestList = document.getElementById("requestList");
const certForm = document.getElementById("certForm");
const domainInput = document.getElementById("domainInput");
const statusInput = document.getElementById("statusInput");

async function loadRequests() {
  const response = await fetch(`${API_BASE}/requests`);
  const requests = await response.json();

  requestList.innerHTML = "";
  requests.forEach((item) => {
    const li = document.createElement("li");
    li.textContent = `${item.id} - ${item.domain} - ${item.status}`;

    const approveButton = document.createElement("button");
    approveButton.textContent = "Approve";
    approveButton.classList.add("approve-btn");
    approveButton.addEventListener("click", async () => {
      await fetch(`${API_BASE}/requests/${item.id}`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ status: "APPROVED" }),
      });
      loadRequests();
    });

    li.appendChild(approveButton);
    requestList.appendChild(li);
  });
}

loadButton.addEventListener("click", loadRequests);

certForm.addEventListener("submit", async (event) => {
  event.preventDefault();

  await fetch(`${API_BASE}/requests`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      domain: domainInput.value,
      status: statusInput.value,
    }),
  });

  domainInput.value = "";
  statusInput.value = "";
  loadRequests();
});
