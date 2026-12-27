document.addEventListener("DOMContentLoaded", function () {

    const mapElement = document.getElementById("navigationMap");

    // Do nothing on pages without the navigation map.
    if (!mapElement) return;

    const message = document.getElementById("navigationMessage");
    const locateButton = document.getElementById("locateButton");
    const routeButton = document.getElementById("routeButton");
    const destinationInput = document.getElementById("destinationInput");

    const distanceElement = document.getElementById("routeDistance");
    const durationElement = document.getElementById("routeDuration");

    const map = L.map("navigationMap").setView([34, 9], 6);

    L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
        attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
        maxZoom: 19
    }).addTo(map);

    let currentLocation = null;
    let userMarker = null;
    let destinationMarker = null;
    let routeLayer = null;

    function showMessage(text) {
        message.textContent = text;
    }

    // Get current position from the browser.
    locateButton.addEventListener("click", function () {

        if (!navigator.geolocation) {
            showMessage("Geolocation is not supported by this browser.");
            return;
        }

        showMessage("Requesting your location...");
        locateButton.disabled = true;

        navigator.geolocation.getCurrentPosition(
            function (position) {

                currentLocation = [
                    position.coords.latitude,
                    position.coords.longitude
                ];

                if (userMarker) {
                    map.removeLayer(userMarker);
                }

                userMarker = L.marker(currentLocation)
                    .addTo(map)
                    .bindPopup("Your current location")
                    .openPopup();

                map.setView(currentLocation, 16);

                showMessage("Your current location was found.");

                locateButton.disabled = false;
            },

            function (error) {

                const errors = {
                    1: "Location permission was denied.",
                    2: "Your location is currently unavailable.",
                    3: "Location request timed out."
                };

                showMessage(
                    errors[error.code] || "Unable to get your location."
                );

                locateButton.disabled = false;
            },

            {
                enableHighAccuracy: true,
                timeout: 15000,
                maximumAge: 0
            }
        );
    });

    // Search for a destination using OpenStreetMap Nominatim.
    routeButton.addEventListener("click", async function () {

        const destination = destinationInput.value.trim();

        if (!currentLocation) {
            showMessage("Please get your current location first.");
            return;
        }

        if (!destination) {
            showMessage("Please enter a destination.");
            return;
        }

        routeButton.disabled = true;
        showMessage("Searching for your destination...");

        try {

            const searchUrl =
                "https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&q="
                + encodeURIComponent(destination);

            const searchResponse = await fetch(searchUrl);

            if (!searchResponse.ok) {
                throw new Error("Destination search failed.");
            }

            const results = await searchResponse.json();

            if (!results.length) {
                throw new Error("Destination not found. Try another address.");
            }

            const destinationLocation = [
                parseFloat(results[0].lat),
                parseFloat(results[0].lon)
            ];

            if (destinationMarker) {
                map.removeLayer(destinationMarker);
            }

            destinationMarker = L.marker(destinationLocation)
                .addTo(map)
                .bindPopup(results[0].display_name);

            showMessage("Calculating route...");

            const start = [
                currentLocation[1],
                currentLocation[0]
            ].join(",");

            const end = [
                destinationLocation[1],
                destinationLocation[0]
            ].join(",");

            const routeUrl =
                `https://router.project-osrm.org/route/v1/driving/${start};${end}?overview=full&geometries=geojson`;

            const routeResponse = await fetch(routeUrl);

            if (!routeResponse.ok) {
                throw new Error("Route calculation failed.");
            }

            const routeData = await routeResponse.json();

            if (routeData.code !== "Ok" || !routeData.routes.length) {
                throw new Error("No route could be calculated.");
            }

            const route = routeData.routes[0];

            if (routeLayer) {
                map.removeLayer(routeLayer);
            }

            routeLayer = L.geoJSON(route.geometry, {
                style: {
                    color: "#315b91",
                    weight: 6,
                    opacity: 0.85
                }
            }).addTo(map);

            map.fitBounds(routeLayer.getBounds(), {
                padding: [30, 30]
            });

            distanceElement.textContent =
                (route.distance / 1000).toFixed(2) + " km";

            durationElement.textContent =
                Math.round(route.duration / 60) + " min";

            showMessage(
                "Route calculated. Please check that the route is suitable before travelling."
            );

        } catch (error) {

            showMessage(error.message);

            distanceElement.textContent = "--";
            durationElement.textContent = "--";

        } finally {
            routeButton.disabled = false;
        }
    });

});