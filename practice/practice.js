(() => {
  const key = "hub.theme";
  const themes = new Set(["paper", "daylight", "graphite", "midnight", "forest", "espresso"]);
  const applyTheme = (value) => {
    if (value === "midnight") delete document.documentElement.dataset.theme;
    else document.documentElement.dataset.theme = value;
  };
  let initialTheme = "paper";
  try {
    const saved = localStorage.getItem(key);
    if (themes.has(saved)) initialTheme = saved;
  } catch (error) {
    console.warn("Could not read the saved Learning Hub theme.", error);
  }
  applyTheme(initialTheme);

  document.addEventListener("DOMContentLoaded", () => {
    const theme = document.getElementById("theme");
    theme.value = initialTheme;
    document.getElementById("theme-control").hidden = false;
    theme.addEventListener("change", () => {
      applyTheme(theme.value);
      try {
        localStorage.setItem(key, theme.value);
      } catch (error) {
        console.warn("Theme applied but could not be saved.", error);
      }
    });

    const filters = document.getElementById("exercise-filters");
    if (filters) {
      const search = document.getElementById("exercise-search");
      const pattern = document.getElementById("exercise-pattern");
      const level = document.getElementById("exercise-difficulty");
      const kind = document.getElementById("exercise-kind");
      const count = document.getElementById("result-count");
      const groups = [...document.querySelectorAll("[data-group]")].map((group) => {
        const pattern = group.querySelector("h3").textContent;
        const cards = [...group.querySelectorAll("[data-exercise]")].map((card) => ({
          card,
          text: [pattern, ...card.querySelectorAll("h4, :scope > p, .source-links")]
            .map((item) => typeof item === "string" ? item : item.textContent)
            .join(" ").toLowerCase().replace(/[-_]/g, " "),
        }));
        return { group, cards };
      });

      const update = () => {
        const terms = search.value.toLowerCase().replace(/[-_]/g, " ").trim().split(/\s+/).filter(Boolean);
        let visible = 0;
        for (const { group, cards } of groups) {
          let matches = 0;
          const patternMatches = !pattern.value || group.dataset.group === pattern.value;
          for (const { card, text } of cards) {
            const levelMatches = !level.value || card.dataset.difficulty.split(" ").includes(level.value);
            const kindMatches = !kind.value || card.dataset.kind === kind.value;
            card.hidden = !patternMatches || !levelMatches || !kindMatches || !terms.every((term) => text.includes(term));
            if (!card.hidden) matches++;
          }
          group.hidden = matches === 0;
          visible += matches;
        }
        count.textContent = visible
          ? `${visible} ${visible === 1 ? "exercise" : "exercises"}`
          : "No matching exercises. Try different filters.";
      };

      search.addEventListener("input", update);
      pattern.addEventListener("change", update);
      level.addEventListener("change", update);
      kind.addEventListener("change", update);
      window.addEventListener("hashchange", () => {
        const card = document.getElementById(location.hash.slice(1));
        if (card && card.matches("[data-exercise]") && card.hidden) {
          search.value = pattern.value = level.value = kind.value = "";
          update();
          card.scrollIntoView();
        }
      });
      filters.hidden = false;
      update();
    }

    for (const button of document.querySelectorAll("[data-copy]")) {
      const code = document.getElementById(button.dataset.copy);
      const status = button.closest(".disclosure").querySelector(".copy-status");
      button.hidden = false;
      button.addEventListener("click", async () => {
        try {
          if (!navigator.clipboard) throw new Error("Clipboard access is unavailable.");
          await navigator.clipboard.writeText(code.textContent);
          status.textContent = "Python code copied.";
        } catch (error) {
          console.warn("Could not copy Python code automatically.", error);
          code.parentElement.focus({ preventScroll: true });
          const selection = window.getSelection();
          const range = document.createRange();
          range.selectNodeContents(code);
          selection.removeAllRanges();
          selection.addRange(range);
          status.textContent = "Clipboard unavailable. Code selected; use your browser's Copy command.";
        }
      });
    }
  });
})();
