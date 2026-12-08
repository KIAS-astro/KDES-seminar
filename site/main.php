<html>
<head>
<meta http-equiv="content-type" content="text/html; charset=utf-8">
<link href="style.css?v=3" type="text/css" rel="stylesheet">
</head>
<body>
<p align="center">
<span class='title'>KDES Group Meeting</span></p>
<div id="intro">
<p>The KIAS Dark Energy Science (KDESci) group meeting is a seminar series at the Korea Institute for Advanced Study, held since 2013. Talks cover observational, theoretical, and computational work in cosmology, galaxy formation, and astrophysics broadly.</p>
<p>Meetings are usually held on Mondays at 2:30 pm at KIAS in Seoul. Participants can also join via Zoom.</p>
</div>
<p align="center">
<span class='texts'>
<a href="#2013">2013</a>&nbsp;
<a href="#2014">2014</a>&nbsp;
<a href="#2015">2015</a>&nbsp;
<a href="#2016">2016</a>&nbsp;
<a href="#2017">2017</a>&nbsp;
<a href="#2018">2018</a>&nbsp;
<a href="#2019">2019</a>&nbsp;
<a href="#2020">2020</a>&nbsp;
<a href="#2021">2021</a>&nbsp;
<a href="#2022">2022</a>&nbsp;
<a href="#2023">2023</a>&nbsp;
<a href="#2024">2024</a>&nbsp;
<a href="#2025">2025</a>&nbsp;
<a href="#2026">2026</a>
<span class="home-sep">|</span>
<a href="../" class="home-link">KIAS Astro Home</a>
</span></p>
<hr width=850 align="center" color="#940E0E">
<div id="abstract-toggle-bar">
<button id="abstract-toggle-btn" onclick="toggleAllAbstracts()">Expand All Abstracts</button>
</div>
<script>
function toggleAllAbstracts() {
  var details = document.querySelectorAll('details.abstract');
  var btn = document.getElementById('abstract-toggle-btn');
  var allOpen = Array.from(details).every(function(d) { return d.open; });
  details.forEach(function(d) { d.open = !allOpen; });
  btn.textContent = allOpen ? 'Expand All Abstracts' : 'Collapse All Abstracts';
}
</script>
<?php
        include "2026.html";
        include "2025.html";
        include "2024.html";
        include "2023.html";
        include "2022.html";
        include "2021.html";
        include "2020.html";
        include "2019.html";
        include "2018.html";
	include "2017.html";
	include "2016.html";
	include "2015.html";
	include "2014.html";
	include "2013.html";
?>
</body>
</html>
