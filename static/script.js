document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("profile-form");
  const nameInput = document.getElementById("full-name");
  const bioInput = document.getElementById("short-bio");
  const imageUrlInput = document.getElementById("image-url");
  const generateBtn = document.getElementById("generate-btn");
  const btnSpinner = document.getElementById("loading-spinner");

  const errorBanner = document.getElementById("error-banner");
  const errorMessage = document.getElementById("error-message");

  const emptyState = document.getElementById("empty-state");
  const loadingState = document.getElementById("loading-state");
  const profileCard = document.getElementById("profile-card");

  const cardAvatar = document.getElementById("card-avatar");
  const cardName = document.getElementById("card-name");
  const cardBio = document.getElementById("card-bio");
  const fallbackNote = document.getElementById("image-fallback-note");

  const defaultAvatarUrl = window.DEFAULT_AVATAR_URL || "/static/default-avatar.svg";

  function clearErrors() {
    errorBanner.classList.add("hidden");
    errorMessage.textContent = "";
    nameInput.classList.remove("input-error");
    bioInput.classList.remove("input-error");
    imageUrlInput.classList.remove("input-error");
  }

  function showError(message, field) {
    errorMessage.textContent = message;
    errorBanner.classList.remove("hidden");

    if (field === "name") nameInput.classList.add("input-error");
    if (field === "bio") bioInput.classList.add("input-error");
    if (field === "image_url") imageUrlInput.classList.add("input-error");
  }

  function setLoading(isLoading) {
    generateBtn.disabled = isLoading;
    btnSpinner.classList.toggle("hidden", !isLoading);

    if (isLoading) {
      emptyState.classList.add("hidden");
      profileCard.classList.add("hidden");
      loadingState.classList.remove("hidden");
    } else {
      loadingState.classList.add("hidden");
    }
  }

  function renderProfileCard(profile) {
    cardName.textContent = profile.name;
    cardBio.textContent = profile.bio;
    fallbackNote.classList.add("hidden");

    // Reset handlers before assigning src to avoid stale events
    cardAvatar.onerror = () => {
      cardAvatar.onerror = null;
      cardAvatar.src = defaultAvatarUrl;
      fallbackNote.classList.remove("hidden");
    };

    cardAvatar.alt = `${profile.name}'s profile picture`;
    cardAvatar.src = profile.image_url;

    emptyState.classList.add("hidden");
    profileCard.classList.remove("hidden");
  }

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    clearErrors();

    const payload = {
      name: nameInput.value.trim(),
      bio: bioInput.value.trim(),
      image_url: imageUrlInput.value.trim(),
    };

    setLoading(true);

    try {
      const response = await fetch("/generate_profile", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(payload),
      });

      let data = null;
      try {
        data = await response.json();
      } catch {
        throw new Error("Received an invalid response from the server.");
      }

      if (!response.ok || !data.success) {
        const msg = (data && data.error) || `Request failed with status ${response.status}.`;
        showError(msg, data && data.field);
        if (profileCard.classList.contains("hidden")) {
          emptyState.classList.remove("hidden");
        }
        return;
      }

      renderProfileCard(data.profile);
    } catch (error) {
      const message =
        error instanceof TypeError
          ? "Unable to reach the server. Please ensure the Flask backend is running."
          : error.message || "An unexpected error occurred.";
      showError(message);
      emptyState.classList.remove("hidden");
    } finally {
      setLoading(false);
    }
  });
});
