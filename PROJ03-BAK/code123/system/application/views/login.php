<?php $this->load->helper('form');?>
<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN" "http://www.w3.org/TR/html4/loose.dtd">
<html>
<head>
<meta http-equiv="Content-Type" content="text/html; charset=iso-8859-1">
<title>Login</title>
<link rel="stylesheet" href="css/login.css" type="text/css" >
</head>
<body>
<?php echo form_open('cform'); ?>
<form name="form1" method="post" action="" >
<table width="415" height="150" border="1"  class="formBorder">
	<tr>
		<td height="65" colspan="2" class="loginLabel">
		<div align="center" class="style1">Login</div>
		</td>
		<td width="129">
		<div align="center"><img src="img/mega-bank-a.GIF"></div>
		</td>
	</tr>
	<tr>
		<td width="121" height="27" class="label">User Name</td>
		<td width="135"><input name="txtUserName" type="text" id="txtUserName"
			size="25" maxlength="20" class="textBox" tabindex="1"></td>
		<td><div align="center"><input name="btnSubmit" type="submit" id="btnSubmit"
			value="Submit" class="button" tabindex="3"></div></td>
	</tr>
	<tr>
		<td height="23" class="label">Password</td>
		<td><input name="txtPassword" type="password" id="txtPassword"
			size="25" maxlength="20" class="textBox" tabindex="2"></td>
		<td>&nbsp;</td>
	</tr>
	<tr>
	  <td height="23" colspan="3" class="error_label"><marquee direction="right"><?php echo $errMsg; ?></marquee></td>
    </tr>
</table>

</form>
</body>
</html>
