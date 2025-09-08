<?php $this->load->helper('url'); ?>
<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN" "http://www.w3.org/TR/html4/loose.dtd">
<html>
<head>
<meta http-equiv="Content-Type" content="text/html; charset=iso-8859-1">
<title><?php echo $title; ?></title>
<link rel="stylesheet" type="text/css" href="../../../css/style.css" >
</head>
<script language="javascript">
function checkAll(field)
{
    for(i = 0; i < field.length; i++)
    field[i].checked = true;
}
</script>
<body>
<div id="container">
        <h1>Corporate by TemplateFusion</h1>
<div id="buttons">
        <a href="some"><img src="../../../img/home.jpg"></a>
        <a href="some"><img src="../../../img/mail.jpg"></a>
        <a href="../../site/clogout" title="Logout"><img src="../../../img/secure.jpg"></a>
        </div>     

<div id="navcont">
    <ul id="nav">
        <li><a href="form">Home</a></li>
        <?php foreach($menu as $item){?>
        <li><a href="<?php echo base_url().'index.php/'.$item->menucontroller; ?>"><?php echo $item->menuname; ?></a></li>
        <?php }?>
      <li><a href="../../site/clogout">Logout</a></li>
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
        
  </div>
    

        <div id="content_main">
           <h3>Role Manegement</h3>         
			<form name="myform" method="post" action="submit" onSubmit="return checkForm();">			
			<p>		
				<label>Role Name</label>
			  <input style="background-color: rgb(255, 255, 160);" name="txtRoleName" size="30" type="password" />
			  <label>Activate Role</label>
			  <input type="checkbox" name="isActivated" id="isActivated" value="1"> 
				<br />	
				<label><?php echo $msg; ?></label>
			</p>
		  	
       <hr />
       <h3>Menu Table</h3>
					
			<table>
				<tbody>
                                <tr>
                                    <th width="72"><strong>Menu</strong> ID</th>
                                    <th width="294" valign="middle">Main Menu</th>
                                    <th width="404" valign="middle">Access Menu</th>
                                    <th width="94" valign="middle"><input type="checkbox" id="checkAllbox" name="checkAllbox" onClick="checkAll(document.myform.list)"><input type="hidden" name="hRowValue" id="hRowValue"></th>
				</tr>
				<?php
				$rowclass = 0;
                                $tableNo = 0;
                                $checked = "";
				foreach($tableRole as $item) { ?>
				<tr class="row<?= $rowclass ?>">
                                <?php $tableNo = 1 + $tableNo; ?>
                    <td><?php echo $tableNo;  ?></td>
					<td><?php echo $item->menu;  ?></td>
					<td><?php echo $item->access;  ?></td>
                    <td valign="middle">
                    	<input type="checkbox" id="check[<?= $tableNo; ?>]" name="list" value="1">
					</td>
				</tr>
				<?php
				$rowclass = 1 - $rowclass;
				}
                                ?>
			</tbody></table>
        <hr />
        <input type="submit" name="btnSave" id="btnSave" value="save"/><input type="reset" name="btReset" id="btnReset" value="reset"/>
    </div>
     </form>   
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
