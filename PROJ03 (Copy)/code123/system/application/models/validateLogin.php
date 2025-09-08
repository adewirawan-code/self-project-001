<?php
class ValidateLogin extends Model {

	function ValidateLogin()
	{
		parent::Model();
	}

	
	function getLogin($userName, $password)
	{
		$strUserName = $userName;
		$strPassword = $password;

		$this->load->database();
		$query = $this->db->query("SELECT UserName, Password FROM tUser
					WHERE UserName = '$strUserName' AND Password = sha1('$strPassword')");
		$result =  $query->num_rows();

		if ($result == 1)
		{
			return TRUE;
		}
		else
		{
			return FALSE;
		}
	}
	
	function getMenu($userName)
	{
		$this->load->database();	
		$query = $this->db->query("SELECT menuname, menucontroller 
		                           FROM tmenu WHERE menuparent = 0
		                           AND menuisshow = 1
		                           AND menuid IN (SELECT rolemenuid FROM trole WHERE
		                           roleid = (SELECT roleid FROM taccess WHERE isactive = 1 AND
		                           roleid = (SELECT roleid FROM tuser WHERE username = '$userName')))");
		$result = $query->result();
		return $result;
	}
	
	function getAccess($userName, $menuLock)
	{
		$this->load->database();
		$query = $this->db->query("SELECT menuname, menucontroller FROM tmenu WHERE menulock = $menuLock AND
                                   menuisshow = 1 AND menuparent <> 0 AND menuid IN (SELECT rolemenuid FROM trole WHERE 
                                   roleid = (SELECT roleid FROM taccess WHERE isactive = 1 AND 
                                   roleid = (SELECT roleid FROM tuser WHERE username = '$userName')))");
		$result = $query->result();
		return $result;
	}
	
	
	
}

?>