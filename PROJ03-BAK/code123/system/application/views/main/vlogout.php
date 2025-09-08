<html>
	<head>
		<title><?php echo $title; ?></title>
	</head>
	<body>
		<?php $this->session->sess_destroy(); ?>
		<h1><?php echo $bodyMessage; ?></h1>
	</body>
</html>