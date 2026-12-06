/* Filter the source register by domain and year. No network access: the rows
   are already in the page, and this only hides the ones that do not match. */
(function () {
  "use strict";

  var form = document.getElementById("sources-form");
  var table = document.getElementById("sources-table");
  var status = document.getElementById("sources-status");
  if (!form || !table || !status) {
    return;
  }

  var domain = document.getElementById("domain-filter");
  var year = document.getElementById("year-filter");
  var rows = Array.prototype.slice.call(table.querySelectorAll("tbody tr"));

  function apply() {
    var wantedDomain = domain ? domain.value : "any";
    var wantedYear = year ? year.value : "any";
    var shown = 0;
    rows.forEach(function (row) {
      var ok = (wantedDomain === "any" || row.getAttribute("data-domain") === wantedDomain) &&
        (wantedYear === "any" || row.getAttribute("data-year") === wantedYear);
      row.hidden = !ok;
      if (ok) {
        shown += 1;
      }
    });
    var parts = [];
    if (wantedDomain !== "any") {
      parts.push("domain " + wantedDomain);
    }
    if (wantedYear !== "any") {
      parts.push("year " + wantedYear);
    }
    var scope = parts.length ? " for " + parts.join(" and ") : "";
    status.textContent = "Showing " + shown + " of " + rows.length + " sources" + scope + ".";
  }

  if (domain) {
    domain.addEventListener("change", apply);
  }
  if (year) {
    year.addEventListener("change", apply);
  }
  apply();
})();
