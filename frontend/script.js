const form = document.getElementById("workoutForm");
const results = document.getElementById("results");

form.addEventListener("submit", async function (event) {

    event.preventDefault();

    const userId = document.getElementById("user_id").value;
    const availableTime = document.getElementById("available_time").value;
    const plannedDuration = document.getElementById("planned_duration").value;
    const preferredActivity = document.getElementById("preferred_activity").value;
    const weekNumber = document.getElementById("week_number").value;

    results.innerHTML = "<p>Generating recommendations...</p>";

    const apiURL = `http://127.0.0.1:8000/recommend?user_id=${userId}&available_time=${availableTime}&planned_duration=${plannedDuration}&preferred_activity=${preferredActivity}&week_number=${weekNumber}`;

    try {

        const response = await fetch(apiURL);

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Something went wrong");
        }

        results.innerHTML = `
            <h2>Workout Recommendations</h2>

            <p><strong>User Type:</strong> ${data.user_type}</p>

            <p><strong>Total Workouts:</strong> ${data.total_workouts}</p>

            <h3>Recommended Activities</h3>

            <ul>
                ${data.recommendations.map(item => `
                    <li>
                        ${item.activity} - ${item.score}%
                    </li>
                `).join("")}
            </ul>
        `;

    } catch (error) {

        results.innerHTML = `
            <p>Error: ${error.message}</p>
            <p>Please check whether the FastAPI server is running.</p>
        `;

    }

});