const form = document.querySelector("#shortenForm");
const status = document.querySelector("#status");
const links = document.querySelector("#links");

async function request(path, options = {}) {
  const response = await fetch(path, { headers: { "Content-Type": "application/json" }, ...options });
  if (!response.ok) {
    const data = await response.json().catch(() => ({}));
    throw new Error(data.detail || "Request failed");
  }
  return response.json();
}

async function loadLinks() {
  const data = await request("/api/links");
  links.innerHTML = data.links.length ? "" : `<article class="empty">No links yet. ShortNeko is stretching.</article>`;
  data.links.forEach((link) => {
    const card = document.createElement("article");
    card.className = "link-card";
    card.innerHTML = `
      <strong><a href="/${link.code}" target="_blank">/${link.code}</a></strong>
      <p>${link.original_url}</p>
      <span>${link.clicks} clicks</span>
    `;
    links.append(card);
  });
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  try {
    const payload = {
      url: document.querySelector("#url").value,
      custom_code: document.querySelector("#customCode").value || null,
    };
    const data = await request("/api/shorten", { method: "POST", body: JSON.stringify(payload) });
    status.innerHTML = `Created: <a href="${data.short_url}" target="_blank">${location.origin}${data.short_url}</a>`;
    form.reset();
    await loadLinks();
  } catch (error) {
    status.textContent = error.message;
  }
});

loadLinks().catch((error) => (status.textContent = error.message));
