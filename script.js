const apiKey = "17c7eb9b41cf21428ec8fb887976851a";

async function getWeather() {
    const city = document.getElementById("city").value;

    if (!city) {
        alert("Please enter a city");
        return;
    }

    try {
        // WEATHER API
        const url = `https://api.openweathermap.org/data/2.5/weather?q=${city}&appid=${apiKey}&units=metric`;
        const res = await fetch(url);
        const data = await res.json();

        if (data.cod !== 200) {
            alert("City not found!");
            return;
        }

        const temp = data.main.temp;
        const humidity = data.main.humidity;
        const wind = data.wind.speed;
        const condition = data.weather[0].main;

        // UI
        document.getElementById("location").innerText = city;
        document.getElementById("temp").innerText = "Temp: " + temp + " \u00B0C";
        document.getElementById("condition").innerText = condition;
        document.getElementById("humidity").innerText = "Humidity: " + humidity;
        document.getElementById("wind").innerText = "Wind: " + wind;

        // Label
        let label = "Cloudy";
        if (condition.toLowerCase().includes("rain")) label = "Rainy";
        else if (condition.toLowerCase().includes("clear")) label = "Sunny";

        // SAVE
        await fetch("http://127.0.0.1:5000/save", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ temp, humidity, condition, label })
        });

        // PREDICT
        const predRes = await fetch("http://127.0.0.1:5000/predict", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ temp, humidity, condition })
        });

        const predData = await predRes.json();

        if (predData.error) {
            document.getElementById("prediction").innerText = "Error: " + predData.error;
        } else {
            document.getElementById("prediction").innerText =
                "Next Weather: " + predData.prediction;
        }

    } catch (error) {
        console.error(error);
        alert("Flask server not running or network error!");
    }
}