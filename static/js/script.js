const slider = document.getElementById("riskSlider");
const output = document.getElementById("riskValue");

if (slider) {
    output.innerHTML = slider.value;

    slider.oninput = function() {
        output.innerHTML = this.value;
    }
}