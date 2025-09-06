<?php $this->load->helper('url'); ?>
<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN" "http://www.w3.org/TR/html4/loose.dtd">
<html>
<head>
<meta http-equiv="Content-Type" content="text/html; charset=iso-8859-1">
<title><?php echo $title; ?></title>
<link rel="stylesheet" type="text/css" href="../../../../css/style.css" >
</head>
<script language="javascript" src="../../../javascript/common.js"></script>
<script language="javascript">
function checkForm()
{
	var valid = true;
	var messages = "Message : \n";
	var userName = document.getElementById("txtUserName").value;
	var password = document.getElementById("txtPassword").values;
	var confPassword = document.getElementById("txtConfPassword").value;
	var email = document.getElementById("txtemail").value;
	var focus = ""
	
	if(trimLR(userName) == "")
	{
		messages = messages + " name are mandatory";
		valid = false;
		focus = "txtUsername";
	}
	if(trimLR(password) == "")
	{
		messga = messages + "password are mandatory";
		valid = false;
		focus = "txtPassword";
	}
	if(trimLR(confPassword) == "")
	{
		messga = messages + "confirming your password are mandatory";
		valid = false;
		focus = "txtConfPassword";
	}
	else if(trimLR(password) != trimLR(confPassword))
	{
		messga = messages + "your password are not identical";
		valid = false;
	}
	if(!valid)
	{
		alert(messages);
		if(focus != "") setBlock(focus):
	}
	
	return valid;
}
</script>
<body>
<div id="container">
        <h1>Corporate by TemplateFusion</h1>
<div id="buttons">
        <a href="some"><img src="../../../../img/home.jpg"></a>
        <a href="some"><img src="../../../../img/mail.jpg"></a>
        <a href="../../../site/clogout" title="Logout"><img src="../../../../img/secure.jpg"></a>
        </div>     

<div id="navcont">
    <ul id="nav">
        <li><a href="form">Home</a></li>
        <?php foreach($menu as $item){?>
        <li><a href="<?php echo base_url().'index.php/'.$item->menucontroller; ?>"><?php echo $item->menuname; ?></a></li>
        <?php }?>
      <li><a href="../../../site/clogout">Logout</a></li>
        <li></li>
    </ul>
</div>    

<div id="info">
        <div id="whatisthis">
            <h2>Access Menu</h2>
            <p>This is accessible menu depending on your role as user, one user can only have one privelleges to application as role. User update are manage by System Administrator</p>
    	</div>
        
            <ul id="templatetypes">
            <?php foreach($access as $item){?>
            <li><a href="<?php echo base_url().'index.php/'.$item->menucontroller; ?>"><?php echo $item->menuname; ?></a></li>
            <?php }?>
            </ul>
        
<!-- You dont need this
<ul id="supportlinks">
            <li><a href="http://templatefusion.org">Template Fusion</a></li>
      <li><a href="http://templatefusion.org/free-templates.php">Free CSS Templates</a></li>
            <li><a href="http://templatefusion.org/premium-templates.php">Premium Templates</a></li>
            <li><a href="http://www.zymic.com/free-templates/articles">Free Articles</a></li>
            <li><a href="http://templatefusion.org/articles/make-money">Make money !</a></li>
          </ul> -->
    </div>
        <div id="content_main">
           <h3>User Manegement</h3>         
			<form method="post" action="<?php echo base_url().'index.php/site/csysadmin/edit'?>" onClick="checkForm()">			
			<p>
                            <?php foreach($userfield as $user) { ?>
                                <label>User ID</label>
			  <input style="background-color: rgb(255, 230, 160);" name="txtUserID" size="10" readonly value="<?php echo $user->userid;  ?>" type="text"/>
				<label>User Name</label>
			  <input style="background-color: rgb(255, 255, 160);" name="txtUserName" value="<?php echo $user->username;  ?>" size="30" type="text" />

				<!--<label>Password</label>
			  <input style="background-color: rgb(255, 255, 160);" name="txtPassword" size="30" value="<?php echo $user->password;  ?>" type="password" />
				
				<label>Confirm Password</label>
			  <input style="background-color: rgb(255, 255, 160);" name="txtConfPassword" size="30" value="<?php echo $user->password;  ?>"  type="password" />
			   Password changes are made in private reset password page -->
                                <label>Email</label>
			  <input style="background-color: rgb(255, 255, 160);" name="txtemail" size="30" value="<?php echo $user->email; ?>"   type="text" />
			  
                          <label>Role Name</label>
			  <select name='roleName' style="background-color: rgb(255, 255, 160);">
			  <?php
                          $roles = '';
                          if($user->roleid) {
                            foreach($genRoleName as $role) {
                                if($user->roleid == $role->roleid) { $roles = "selected" ; }
                                else { $roles = ''; }
                            ?>
			  	<option value='<?=  $role->roleid; ?>'<?= $roles;  ?>><?=  $role->rolename; ?></option>
			  <?php }
                          }?>
			  </select>
                          <label>Activate User</label>
                          <?php
                          $activeValues = '';
                          if($user->isLogin == "1") { $activeValues = "checked"; }
                            else { $activeValues = ""; }
                          ?>
                          <input type="checkbox" name="isActivated" id="isActivated" value="1"  <?= $activeValues; ?>> 
                          <?php } ?>
				<br />	
				<input class="editButton" type="submit" name="btnEdit" value="Edit"/><input class="editButton" type="submit" name="btnDelete" value="Delete"/>
			</p>
		  </form>	
       <hr />
    </div>
            
    <!-- i dont use this 
    <div id="nav_main">
        <h4>OUR PARTNERS</h4>
        <ul>
            <li><a href="#">TemplateFusion</a></li>
            <li><a href="#">TemplateFusion</a></li>
            <li><a href="#">TemplateFusion</a></li>
            <li><a href="#">TemplateFusion</a></li>
            <li><a href="#">TemplateFusion</a></li>
            <li><a href="#">TemplateFusion</a></li>
            <li><a href="#">TemplateFusion</a></li>
            <li><a href="#">TemplateFusion</a></li>
            <li><a href="#">TemplateFusion</a></li>
            <li><a href="#">TemplateFusion</a></li>
            <li><a href="#">TemplateFusion</a></li>
            <li><a href="#">TemplateFusion</a></li>
      </ul>
  </div> end in here -->
    
    
</div>

<div id="footer">
         <div id="copyright">Copyright &copy; 2007-2008 Yoursite.com - <a href="http://templatefusion.org">Free CSS Template</a> by <a href="http://templatefusion.org">Template<b>Fusion</b></a> and <a href="http://zymic.com">Zymic</a></div>
        <ul id="nav_footer">
        <li><a href="#">Home</a> |</li>
        <li>&nbsp;<a href="#">Contact</a> |</li>
        <li>&nbsp;<a href="#">Support</a></li>
        </ul>
    
</div>

</body>
</html>
