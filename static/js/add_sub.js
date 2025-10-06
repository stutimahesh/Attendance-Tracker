/*static/js/add_sub.js*/
const dayButtons = document.querySelectorAll(".day-btn");
let selectedDays=[];

dayButtons.forEach(btn => {
    btn.addEventListener("click",() => {
        const day = btn.getAttribute("data-day");

        if (selectedDays.includes(day)){
            selectedDays = selectedDays.filter( d => d !=day);
            btn.classList.remove("selected");
            btn.textContent = day;
        }
        else {
            selectedDays.push(day);
            btn.classList.add("selected");
            btn.textContent = day + "❌"
        }
    })
});
function collectDays() {
    document.getElementById("daysInput").value = selectedDays.join(",");
}