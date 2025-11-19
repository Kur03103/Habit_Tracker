// habits/static/habits/app.js

// Theme toggle with localStorage
(function () {
  const storageKey = "habit-theme-dark";
  function applyTheme(isDark) {
    if (isDark) document.body.classList.add("dark");
    else document.body.classList.remove("dark");
  }
  const saved = localStorage.getItem(storageKey);
  applyTheme(saved === "1");

  const toggles = document.querySelectorAll("#theme-toggle, #theme-toggle-2");
  toggles.forEach(btn => {
    if (!btn) return;
    btn.addEventListener("click", () => {
      const isDark = document.body.classList.toggle("dark");
      localStorage.setItem(storageKey, isDark ? "1" : "0");
    });
  });
})();

// Edit modal
(function () {
  const modal = document.getElementById("edit-modal");
  const form = document.getElementById("edit-form");
  const nameInput = form ? form.querySelector("input[name='name']") : null;
  const editBase = document.body.getAttribute("data-edit-base"); // template-provided base url

  window.openEditModal = function (buttonEl) {
    const id = buttonEl.getAttribute("data-edit-id");
    const name = buttonEl.getAttribute("data-edit-name");
    if (!modal || !form || !nameInput || !editBase) return;

    form.action = editBase.replace("0", id);
    nameInput.value = name;

    modal.classList.add("open");
    modal.setAttribute("aria-hidden", "false");
    nameInput.focus();
  };

  window.closeEditModal = function () {
    if (!modal) return;
    modal.classList.remove("open");
    modal.setAttribute("aria-hidden", "true");
  };

  if (modal) {
    modal.addEventListener("click", function (ev) {
      if (ev.target === modal) closeEditModal();
    });
  }
})();

// Delete confirmation
function confirmDelete() {
  return confirm("Are you sure you want to delete this habit? This action cannot be undone.");
}
