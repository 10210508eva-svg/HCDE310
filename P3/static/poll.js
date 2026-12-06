// poll.js: our depth item (multiplayer).
// Every 3 seconds, ask the server if anything changed in this group
// (someone joined, someone voted, voting started, or there's a winner).
// If it changed, reload the page so everyone sees the same thing.

const groupId = document.body.dataset.groupId;
let lastVersion = null;
let busy = false;

// Don't reload while someone is typing or choosing (they'd lose what they picked)
document.addEventListener("input", function () {
  busy = true;
});
document.addEventListener("change", function () {
  busy = true;
});

async function checkForChanges() {
  try {
    const response = await fetch("/group/" + groupId + "/status");
    if (!response.ok) return;
    const data = await response.json();

    if (lastVersion === null) {
      lastVersion = data.version;          // first check: just remember it
    } else if (data.version !== lastVersion && !busy) {
      window.location.reload();            // something changed: show the new page
    }
  } catch (error) {
    // No connection for a moment: try again next time
  }
}

if (groupId) {
  setInterval(checkForChanges, 3000);      // every 3 seconds
  checkForChanges();
}
