# GDC-Audit-Pro
<DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
</head>
<body>
	<h2>Automated Infrastructure Auditor</h2>
	<p>
		Manual audits take a considerable amount of time and can 
		be proned to human error.  Based on my experience, I coded 
		a Python-based utility designed to automate the 
		verification of server health and network porting logs. 
		This tool simulates the transition from manual 
		"paper-and-clipboard" auditing to digital, script-based 
		verification.
	</p>
	<h2>Key Features:</h2>
	<ul>
		<li>Inventory Parsing - Reads server/switch data from CSV/JSON.</li>
		<li>Health Verification - Simulates "pinging" or status checks on hardware.</li>
		<li>
			Discrepancy Reporting - Identifies where the "Live" state doesn't match 
			the "Database" state (crucial for restriping/porting audits).
		</li>
	</ul>
	<h1>GDC-Audit-Pro-v2</h1>
	<p>
		The first version uses a regular for loop to process an audit,
		which would take hours to do in a real production environment.
		Version 2 uses Pandas to process the audit, which is faster
		and can scale to handle 10 servers or 10,000 servers.  Error
		handling has also been implemented to prevent crashes if files
		or values aren't found.
	</p>
</body>
</html>