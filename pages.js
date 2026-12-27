// THE LAST DYNASTY — Season 1 published pages.
// To add a new page: drop pages/page-NN.jpg in the pages/ folder,
// run `python3 make-web-images.py`, then add one line below.
// Pages 01-05 are the creator's original pages, in his order.
// Muse's generated pages start at page 06.
window.TOTAL_PAGES = 80;
window.PAGES = [
  { n: 1, title: "The Silence Before the Storm" },
  { n: 2, title: "The Mysterious Envelope" },
  { n: 3, title: "The Seven of the Alliance" },
  { n: 4, title: "The Buried History" },
  { n: 5, title: "The Mexican Connection" },
  { n: 6, title: "The India File" },
  { n: 7, title: "The Journalist's Question" },
  { n: 8, title: "Madras Dosa House" },
  { n: 9, title: "Ten Minutes" },
  { n: 10, title: "One of Them" },
  { n: 11, title: "The Other Aditya" },
  { n: 12, title: "Two Separate Files" },
  { n: 13, title: "Two Dates" },
  { n: 14, title: "Simran's Album" },
  { n: 15, title: "The Paint Is Wrong" },
  { n: 16, title: "The Archive" },
  { n: 17, title: "Six Negatives" },
  { n: 18, title: "Another Name" },
  { n: 19, title: "What He Came to Say" },
  { n: 20, title: "No Proof" },
  { n: 21, title: "The Carbon Copy" },
  { n: 22, title: "Blue Ink" },
  { n: 23, title: "The Message" },
  { n: 24, title: "After the Attack" },
  { n: 25, title: "Seven Envelopes" },
  { n: 26, title: "Where to Ask" },
  { n: 27, title: "The Road to Gurugram" },
  { n: 28, title: "Madras Dosa House" },
  { n: 29, title: "Closing Time" },
  { n: 30, title: "Seven Dosas" },
  { n: 31, title: "The Uncut Video" },
  { n: 32, title: "What Was Cut" },
  { n: 33, title: "The First Frame" },
  { n: 34, title: "Two Questions" },
  { n: 35, title: "Publish or Wait" },
];
window.pageImage = function (n) {
  return "pages/page-" + String(n).padStart(2, "0") + ".svg";
};
