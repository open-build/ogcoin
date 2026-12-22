export function listingURL(value) {
  const match = /^https:\/\/collab\.buildly\.io\/marketplace\/app\/([a-zA-Z0-9_-]{1,100})\/?$/.exec(value.trim());
  if (!match) throw new Error("Use a listing like https://collab.buildly.io/marketplace/app/publisher/ without extra parameters.");
  return "https://collab.buildly.io/marketplace/app/" + match[1] + "/";
}
