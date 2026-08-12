document.addEventListener("DOMContentLoaded", function () {

    if (typeof budgetData === "undefined") {
        return;
    }

    // -------------------------
    // PIE CHART
    // -------------------------

    const pieCanvas = document.getElementById("pieChart");

    if (pieCanvas) {

        new Chart(pieCanvas, {

            type: "pie",

            data: {

                labels: budgetData.pie_chart.labels,

                datasets: [

                    {

                        data: budgetData.pie_chart.values,

                        backgroundColor: [

                            "#4CAF50",
                            "#2196F3",
                            "#FFC107",
                            "#9C27B0",
                            "#FF5722",
                            "#607D8B"

                        ]

                    }

                ]

            },

            options: {

                responsive: true,

                plugins: {

                    legend: {

                        position: "bottom"

                    }

                }

            }

        });

    }

    // -------------------------
    // BAR CHART
    // -------------------------

    const barCanvas = document.getElementById("barChart");

    if (barCanvas) {

        new Chart(barCanvas, {

            type: "bar",

            data: {

                labels: budgetData.bar_chart.labels,

                datasets: [

                    {

                        label: "Amount (₹)",

                        data: budgetData.bar_chart.values,

                        backgroundColor: [

                            "#4CAF50",
                            "#2196F3",
                            "#FFC107",
                            "#9C27B0",
                            "#FF5722",
                            "#607D8B"

                        ]

                    }

                ]

            },

            options: {

                responsive: true,

                scales: {

                    y: {

                        beginAtZero: true

                    }

                }

            }

        });

    }

});