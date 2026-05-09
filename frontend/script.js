const API = "http://127.0.0.1:8000";

async function fetchApps() {
  const res = await fetch(`${API}/applications`);
  const apps = await res.json();

  const tbody = document.getElementById("apps");
  tbody.innerHTML = "";

  for (const app of apps) {
    const row = document.createElement("tr");
    row.className = `row-${app.status}`;
    const statusSelect = document.createElement("select");
    statusSelect.innerHTML = `<option>${app.status}</option>`;
    loadTransitions(app.status, statusSelect);

    statusSelect.className = `status-${app.status}`;

    statusSelect.onchange = () =>
      updateStatus(app.id, statusSelect.value);

    row.innerHTML = `
      <td>${app.company}</td>
      <td>${app.role}</td>
      <td></td>
      <td>${app.date_applied}</td>
      <td>${app.notes || ""}</td>
      <td>
        <button class="delete-btn" onclick="deleteApp(${app.id})">✖️</button>
      </td>
    `;

    row.children[2].appendChild(statusSelect);
    tbody.appendChild(row);
  }
}

async function fetchTopApps() {
  const res = await fetch(`${API}/applications/top/3`);
  const apps = await res.json();

  const container = document.getElementById("topApps");

  container.innerHTML = "";

  apps.forEach(app => {
    const card = document.createElement("div");

    card.className = "priority-card";

    card.innerHTML = `
      <h3>${app.company}</h3>
      <p><strong>Role:</strong> ${app.role}</p>
      <p><strong>Status:</strong> ${app.status}</p>
      <p><strong>Date:</strong> ${app.date_applied}</p>
    `;

    container.appendChild(card);
  });
}

async function searchCompany() {

  const company =
    document.getElementById("searchCompany").value;

  const res = await fetch(
    `${API}/applications/company/${company}`
  );

  const apps = await res.json();

  const tbody = document.getElementById("apps");

  tbody.innerHTML = "";

  for (const app of apps) {

    const row = document.createElement("tr");

    row.className = `row-${app.status}`;

    const statusSelect =
      document.createElement("select");

    statusSelect.innerHTML =
      `<option>${app.status}</option>`;

    loadTransitions(app.status, statusSelect);

    statusSelect.className =
      `status-${app.status}`;

    statusSelect.onchange = () =>
      updateStatus(app.id, statusSelect.value);

    row.innerHTML = `
      <td>${app.company}</td>
      <td>${app.role}</td>
      <td></td>
      <td>${app.date_applied}</td>
      <td>${app.notes || ""}</td>
      <td>
        <button
          class="delete-btn"
          onclick="deleteApp(${app.id})">
          ✖️
        </button>
      </td>
    `;

    row.children[2].appendChild(statusSelect);

    tbody.appendChild(row);
  }
}

async function loadTransitions(current, select) {
  const res = await fetch(`${API}/status-transitions/${current}`);
  const transitions = await res.json();

  transitions.forEach(s => {
    const opt = document.createElement("option");
    opt.value = s;
    opt.textContent = s;
    select.appendChild(opt);
  });
}

async function updateStatus(id, status) {
  const res = await fetch(`${API}/applications/${id}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ new_status: status })
  });

  if (!res.ok) {
    const err = await res.json();
    alert(err.detail || "Something went wrong");
  }

  fetchApps();
  fetchTopApps();
}

async function deleteApp(id) {
  await fetch(`${API}/applications/${id}`, { method: "DELETE" });
  fetchApps();
}

document.getElementById("appForm").onsubmit = async e => {
  e.preventDefault();

  const data = {
    company: document.getElementById("company").value,
    role: document.getElementById("role").value,
    status: document.getElementById("status").value,
    date_applied: document.getElementById("date_applied").value,
    notes: document.getElementById("notes").value || null
  };

  await fetch(`${API}/applications`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data)
  });

  e.target.reset();
  fetchApps();
  fetchTopApps();
};


fetchApps();
fetchTopApps();


