import qrcode from "qrcode-generator";
import { listingURL } from "./merchant-link.js";
import { calculateImpactSplit } from "./impact-math.js";

const el = id => document.getElementById(id);
function render() {
  el("message").textContent = "";
  el("exports").hidden = true;
  el("invalid").textContent = "";
  let url;
  try {
    url = listingURL(el("listing").value);
  } catch (error) {
    el("invalid").textContent = error.message;
    return;
  }
  const code = qrcode(0, "M");
  code.addData(url);
  code.make();
  const svg = code.createSvgTag({cellSize: 8, margin: 32, alt: "QR code for " + url});
  el("qr").innerHTML = svg;
  el("download").href = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg);
  const sample = el("sample");
  sample.href = url;
  sample.textContent = el("label").value;
  sample.style.cssText = "display:inline-block;background:#174f88;color:white;border-radius:10px;padding:12px 20px;text-decoration:none;font:600 16px system-ui,sans-serif";
  const button = sample.cloneNode(true);
  button.removeAttribute("id");
  el("snippet").value = button.outerHTML;
  el("destination").textContent = url;
  el("exports").hidden = false;
}

function estimate() {
  el("totals").hidden = true;
  el("priceError").textContent = "";
  try {
    const split = calculateImpactSplit(el("amount").value);
    el("seller").textContent = split.recipient + " OGC";
    el("impact").textContent = split.contribution + " OGC";
    el("totals").hidden = false;
  } catch (error) {
    el("priceError").textContent = error.message;
  }
}

for (const [id, target] of [["copy","snippet"],["link","destination"]]) {
  el(id).onclick = async () => {
    const node = el(target);
    try {
      await navigator.clipboard.writeText(node.value || node.textContent);
      el("message").textContent = id === "copy" ? "HTML copied." : "Link copied.";
    } catch {
      if (node.select) node.select();
      else window.getSelection().selectAllChildren(node);
      el("message").textContent = "Text selected. Use your device’s Copy command.";
    }
  };
}
el("listing").oninput = el("label").onchange = render;
el("amount").oninput = estimate;
el("reset").onclick = () => {
  el("listing").value = el("listing").defaultValue;
  el("label").selectedIndex = 0;
  render();
};
render();
estimate();
