let analyticsChart = null;

const REFRESH_INTERVAL = 30000;

// ----------------------------------------
// Socket.IO Live Updates
// ----------------------------------------

const socket = io();

socket.on("connect", () => {

    console.log("Connected to dashboard.");

});

socket.on("refresh_dashboard", (data) => {

    console.log("Live update received:", data);

    refreshDashboard();

});


// ----------------------------------------
// API Request Helper
// ----------------------------------------

async function apiRequest(url, method = "GET") {

    const response = await fetch(url, {

        method: method

    });

    return await response.json();

}


// ----------------------------------------
// Button State
// ----------------------------------------

function setButtonState(buttonId, disabled) {

    const button = document.getElementById(buttonId);

    if (button) {

        button.disabled = disabled;

    }

}


// ----------------------------------------
// Load Analytics Chart
// ----------------------------------------

async function loadAnalytics() {

    try {

        const data = await apiRequest("/api/analytics");

        const labels = [];
        const likes = [];
        const replies = [];
        const reposts = [];
        const impressions = [];

        data.reverse();

        data.forEach(item => {

            labels.push("Tweet " + item.tweet_id);
            likes.push(item.likes);
            replies.push(item.replies);
            reposts.push(item.reposts);
            impressions.push(item.impressions);

        });

        const ctx = document
            .getElementById("analyticsChart")
            .getContext("2d");

        if (analyticsChart) {

            analyticsChart.destroy();

        }

        analyticsChart = new Chart(ctx, {

            type: "line",

            data: {

                labels: labels,

                datasets: [

                    {
                        label: "Likes",
                        data: likes,
                        borderWidth: 2,
                        tension: 0.3
                    },

                    {
                        label: "Replies",
                        data: replies,
                        borderWidth: 2,
                        tension: 0.3
                    },

                    {
                        label: "Reposts",
                        data: reposts,
                        borderWidth: 2,
                        tension: 0.3
                    },

                    {
                        label: "Impressions",
                        data: impressions,
                        borderWidth: 2,
                        tension: 0.3
                    }

                ]

            },

            options: {

                responsive: true,

                maintainAspectRatio: false,

                plugins: {

                    legend: {
                        position: "top"
                    }

                }

            }

        });

    }

    catch (error) {

        console.error("Analytics Error:", error);

    }

}


// ----------------------------------------
// Refresh Dashboard
// ----------------------------------------

async function refreshDashboard() {

    try {

        await loadAnalytics();

        console.log(
            "Dashboard refreshed:",
            new Date().toLocaleTimeString()
        );

    }

    catch (error) {

        console.error(error);

    }

}


// ----------------------------------------
// Post Tweet
// ----------------------------------------

async function postNow() {

    setButtonState("postBtn", true);

    try {

        const data = await apiRequest("/post", "POST");

        if (data.success) {

            alert(data.message);

            refreshDashboard();

        } else {

            alert(data.message);

        }

    }

    catch (error) {

        console.error(error);

        alert("Post failed.");

    }

    finally {

        setButtonState("postBtn", false);

    }

}


// ----------------------------------------
// Update Analytics
// ----------------------------------------

async function updateAnalytics() {

    setButtonState("analyticsBtn", true);

    try {

        const data = await apiRequest("/update-analytics", "POST");

        if (data.success) {

            alert("Analytics updated successfully.");

            refreshDashboard();

        } else {

            alert(data.message);

        }

    }

    catch (error) {

        console.error(error);

        alert("Analytics update failed.");

    }

    finally {

        setButtonState("analyticsBtn", false);

    }

}


// ----------------------------------------
// Check Mentions
// ----------------------------------------

async function checkMentions() {

    setButtonState("mentionsBtn", true);

    try {

        const data = await apiRequest("/check-mentions", "POST");

        if (data.success) {

            alert(`${data.processed} mentions processed.`);

            refreshDashboard();

        } else {

            alert(data.message);

        }

    }

    catch (error) {

        console.error(error);

        alert("Mention check failed.");

    }

    finally {

        setButtonState("mentionsBtn", false);

    }

}


// ----------------------------------------
// Startup
// ----------------------------------------

document.addEventListener("DOMContentLoaded", function () {

    loadAnalytics();

    setInterval(refreshDashboard, REFRESH_INTERVAL);

});