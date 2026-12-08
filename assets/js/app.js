/* ==========================================================================
   bens2i — Interacoes Progressivas (ES6+ puro, sem dependencias)
   ========================================================================== */

(function () {
  "use strict";

  const CONTACT_EMAIL = "contato@bens2i.com";
  const FORMSUBMIT_ENDPOINT = "https://formsubmit.co/ajax/benjibenisi2@gmail.com";
  const THEME_STORAGE_KEY = "portfolio_theme";

  /* ------------------------------------------------------------------------
     Utilitarios seguros para storage e clipboard
     ------------------------------------------------------------------------ */

  function safeStorageGet(key) {
    try {
      return window.localStorage.getItem(key);
    } catch (error) {
      return null;
    }
  }

  function safeStorageSet(key, value) {
    try {
      window.localStorage.setItem(key, value);
    } catch (error) {
      // Ignora falhas em modos restritos ou navegacao anonima
    }
  }

  async function copyTextToClipboard(text) {
    try {
      if (navigator.clipboard && typeof navigator.clipboard.writeText === "function") {
        await navigator.clipboard.writeText(text);
        return true;
      }
    } catch (error) {
      // Fallback abaixo caso a API moderna esteja indisponivel
    }

    try {
      const textarea = document.createElement("textarea");
      textarea.value = text;
      textarea.setAttribute("readonly", "");
      textarea.style.position = "fixed";
      textarea.style.opacity = "0";
      document.body.appendChild(textarea);
      textarea.select();
      const copied = document.execCommand("copy");
      document.body.removeChild(textarea);
      return Boolean(copied);
    } catch (error) {
      return false;
    }
  }

  /* ------------------------------------------------------------------------
     Alternancia de Tema (Claro / Escuro)
     ------------------------------------------------------------------------ */

  function getPreferredTheme() {
    const saved = safeStorageGet(THEME_STORAGE_KEY);
    if (saved === "dark" || saved === "light") {
      return saved;
    }
    const currentAttr = document.documentElement.getAttribute("data-theme");
    if (currentAttr === "dark" || currentAttr === "light") {
      return currentAttr;
    }
    if (window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches) {
      return "dark";
    }
    return "light";
  }

  function applyTheme(theme, toggleButton) {
    const normalized = theme === "dark" ? "dark" : "light";
    document.documentElement.setAttribute("data-theme", normalized);

    if (toggleButton) {
      const isDark = normalized === "dark";
      toggleButton.setAttribute(
        "aria-label",
        isDark ? "Ativar tema claro" : "Ativar tema escuro"
      );
      toggleButton.setAttribute("aria-pressed", String(isDark));
    }
  }

  function initThemeToggle() {
    const toggleButton = document.getElementById("theme-toggle");
    applyTheme(getPreferredTheme(), toggleButton);

    if (!toggleButton) {
      return;
    }

    toggleButton.addEventListener("click", () => {
      const current = document.documentElement.getAttribute("data-theme") === "dark"
        ? "dark"
        : "light";
      const next = current === "dark" ? "light" : "dark";
      applyTheme(next, toggleButton);
      safeStorageSet(THEME_STORAGE_KEY, next);
    });
  }

  /* ------------------------------------------------------------------------
     Pre-selecao de Demonstracao no Formulario de Contato
     ------------------------------------------------------------------------ */

  function initDemoButtons() {
    const demoButtons = document.querySelectorAll("[data-demo-title]");
    const contactSection = document.getElementById("contato");
    const interestSelect = document.getElementById("interest");
    const messageField = document.getElementById("message");

    if (!demoButtons.length) {
      return;
    }

    demoButtons.forEach((button) => {
      button.addEventListener("click", () => {
        const demoTitle = button.getAttribute("data-demo-title");

        if (interestSelect && demoTitle) {
          const hasMatchingOption = Array.from(interestSelect.options).some(
            (option) => option.value === demoTitle
          );
          if (hasMatchingOption) {
            interestSelect.value = demoTitle;
          }
        }

        if (contactSection) {
          contactSection.scrollIntoView({ behavior: "smooth", block: "start" });
        }

        if (messageField) {
          window.setTimeout(() => {
            messageField.focus({ preventScroll: true });
          }, 350);
        }
      });
    });
  }

  /* ------------------------------------------------------------------------
     Botoes de Copia Rapida do E-mail
     ------------------------------------------------------------------------ */

  function initCopyEmailButtons() {
    const copyButtons = document.querySelectorAll("[data-copy-email]");

    copyButtons.forEach((button) => {
      let resetTimer = null;
      const defaultLabel = button.textContent.trim() || "Copiar e-mail";

      button.addEventListener("click", async () => {
        const copied = await copyTextToClipboard(CONTACT_EMAIL);

        if (resetTimer) {
          window.clearTimeout(resetTimer);
        }

        button.textContent = copied ? "E-mail copiado!" : CONTACT_EMAIL;

        resetTimer = window.setTimeout(() => {
          button.textContent = defaultLabel;
          resetTimer = null;
        }, 2500);
      });
    });
  }

  /* ------------------------------------------------------------------------
     Envio Resiliente do Formulario de Contato com Fallback mailto:
     ------------------------------------------------------------------------ */

  function buildMailtoHref(payload) {
    const subject = `[bens2i] ${payload.interest || "Contato pelo site"}`;
    const bodyLines = [
      `Nome: ${payload.name}`,
      `E-mail: ${payload.email}`,
      `Celular: ${payload.phone}`,
      `Assunto / Ferramenta: ${payload.interest}`,
      "",
      "Mensagem:",
      payload.message
    ];
    const params = `subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(bodyLines.join("\n"))}`;
    return `mailto:${CONTACT_EMAIL}?${params}`;
  }

  function showFormStatus(statusElement, type, message) {
    if (!statusElement) {
      return;
    }
    statusElement.textContent = message;
    statusElement.classList.remove("form-status--success", "form-status--error");
    statusElement.classList.add(
      type === "success" ? "form-status--success" : "form-status--error"
    );
    statusElement.hidden = false;
  }

  function initContactForm() {
    const form = document.getElementById("contact-form");
    const submitButton = document.getElementById("submit-btn");
    const statusBox = document.getElementById("form-status");
    const fallbackBox = document.getElementById("contact-fallback");
    const fallbackMailto = document.getElementById("fallback-mailto");

    if (!form || !submitButton) {
      return;
    }

    const defaultButtonText = submitButton.textContent.trim() || "Enviar mensagem";

    form.addEventListener("submit", async (event) => {
      event.preventDefault();

      const nameField = document.getElementById("name");
      const emailField = document.getElementById("email");
      const phoneField = document.getElementById("phone");
      const interestField = document.getElementById("interest");
      const messageField = document.getElementById("message");

      const payload = {
        name: nameField ? nameField.value.trim() : "",
        email: emailField ? emailField.value.trim() : "",
        phone: phoneField ? phoneField.value.trim() : "",
        interest: interestField ? interestField.value.trim() : "Outro cenário",
        message: messageField ? messageField.value.trim() : ""
      };

      if (!payload.name || !payload.email || !payload.phone || !payload.message) {
        showFormStatus(
          statusBox,
          "error",
          "Por favor, preencha nome, e-mail, celular e mensagem antes de enviar."
        );
        if (!payload.name && nameField) {
          nameField.focus();
        } else if (!payload.email && emailField) {
          emailField.focus();
        } else if (!payload.phone && phoneField) {
          phoneField.focus();
        } else if (!payload.message && messageField) {
          messageField.focus();
        }
        return;
      }

      if (emailField && !emailField.checkValidity()) {
        showFormStatus(
          statusBox,
          "error",
          "Por favor, informe um endereço de e-mail válido."
        );
        emailField.focus();
        return;
      }

      if (fallbackBox) {
        fallbackBox.hidden = true;
      }
      if (statusBox) {
        statusBox.hidden = true;
      }

      submitButton.disabled = true;
      submitButton.textContent = "Enviando...";

      try {
        const formData = new FormData();
        formData.append("name", payload.name);
        formData.append("email", payload.email);
        formData.append("phone", payload.phone);
        formData.append("interest", payload.interest);
        formData.append("message", payload.message);
        formData.append("_subject", `[bens2i] ${payload.interest}`);
        formData.append("_captcha", "false");
        formData.append("_template", "table");

        const response = await fetch(FORMSUBMIT_ENDPOINT, {
          method: "POST",
          headers: {
            Accept: "application/json"
          },
          body: formData
        });

        let result = null;
        try {
          result = await response.json();
        } catch (parseError) {
          result = null;
        }

        const isExplicitFailure =
          result && (result.success === false || result.success === "false");

        if (!response.ok || isExplicitFailure) {
          const serverMsg =
            result && typeof result.message === "string" ? result.message : "";
          const err = new Error(serverMsg || "Falha ao enviar o formulário.");
          err.serverMessage = serverMsg;
          throw err;
        }

        showFormStatus(
          statusBox,
          "success",
          "Mensagem enviada com sucesso! Retornaremos o contato em breve pelo e-mail ou celular informado."
        );
        form.reset();
      } catch (error) {
        const serverMsg =
          error && typeof error.serverMessage === "string"
            ? error.serverMessage.toLowerCase()
            : "";

        const friendlyError = serverMsg.includes("activation")
          ? "O formulário aguarda a confirmação inicial (e-mail de ativação enviado pelo FormSubmit). Enquanto isso, você pode enviar sua mensagem diretamente para contato@bens2i.com abaixo."
          : "Não foi possível concluir o envio automático agora. Você pode enviar sua mensagem diretamente pelo seu aplicativo de e-mail ou copiar nosso endereço abaixo.";

        showFormStatus(statusBox, "error", friendlyError);

        if (fallbackMailto) {
          fallbackMailto.setAttribute("href", buildMailtoHref(payload));
        }
        if (fallbackBox) {
          fallbackBox.hidden = false;
        }
      } finally {
        submitButton.disabled = false;
        submitButton.textContent = defaultButtonText;
      }
    });
  }

  /* ------------------------------------------------------------------------
     Inicializacao
     ------------------------------------------------------------------------ */

  document.addEventListener("DOMContentLoaded", () => {
    initThemeToggle();
    initDemoButtons();
    initCopyEmailButtons();
    initContactForm();
  });
})();
