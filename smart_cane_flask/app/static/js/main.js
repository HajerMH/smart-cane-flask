
document.addEventListener("DOMContentLoaded", function () {

    // =========================
    // SOS EMERGENCY
    // =========================

    const sosButton = document.getElementById("sosButton");
    const sosMessage = document.getElementById("sosMessage");

    if (sosButton) {
        sosButton.addEventListener("click", async function () {

            const confirmed = window.confirm(
                "Do you want to record an emergency SOS alert?"
            );

            if (!confirmed) return;

            sosButton.disabled = true;

            if (sosMessage) {
                sosMessage.textContent = "Recording emergency alert...";
            }

            let latitude = null;
            let longitude = null;

            // Try to obtain GPS coordinates
            if (navigator.geolocation) {
                try {
                    const position = await new Promise((resolve, reject) => {
                        navigator.geolocation.getCurrentPosition(
                            resolve,
                            reject,
                            {
                                enableHighAccuracy: true,
                                timeout: 10000
                            }
                        );
                    });

                    latitude = position.coords.latitude;
                    longitude = position.coords.longitude;

                } catch (error) {
                    console.warn("GPS unavailable:", error.message);
                }
            }

            try {
                const csrfToken = document.querySelector(
                    'meta[name="csrf-token"]'
                ).content;

                const response = await fetch("/emergency/activate", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json",
                        "X-CSRFToken": csrfToken
                    },
                    body: JSON.stringify({
                        latitude: latitude,
                        longitude: longitude
                    })
                });

                const result = await response.json();

                if (!response.ok) {
                    throw new Error(
                        result.message || "Could not record emergency alert."
                    );
                }

                const successMessage =
                    `SOS recorded successfully. Event ID: ${result.event_id}`;

                if (sosMessage) {
                    sosMessage.textContent = successMessage;
                } else {
                    alert(successMessage);
                }

            } catch (error) {
                if (sosMessage) {
                    sosMessage.textContent = error.message;
                } else {
                    alert(error.message);
                }

            } finally {
                sosButton.disabled = false;
            }
        });
    }

    // =========================
    // LANGUAGE BUTTON
    // =========================

    const languageButton =
        document.getElementById("languageButton");

    if (languageButton) {
        languageButton.addEventListener("click", function () {
            window.location.href = "/settings";
        });
    }

});
