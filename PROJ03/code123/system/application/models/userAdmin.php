<?php
class UserAdmin extends Model {
	
	function UserAdmin()
	{
		parent::Model();
	}
	
	// show rolename, roleid from taccess
	function generateUserRole()
	{
		$this->load->database();
		$query = $this->db->query("SELECT DISTINCT(rolename), roleid FROM tAccess"); // query when user is sysadmin
		$result = $query->result();
		return $result;	
	}
	
	// inserting new data into table
	function insertData($tableName, $aData)
	{
		$this->load->database();
		$this->db->insert($tableName, $aData);
		$this->db->close();
	}
	
	// check if existing user already exist in table and good to go for updating
	function checkUserName($userName)
	{
		$this->load->database();
		$query = $this->db->query("SELECT username FROM tUser WHERE username = '$userName'");
		$result = $query->num_rows();
		$this->db->close();
		return $result;
	}
	
	// view tuser table
	function generateUserTable()
	{
		$this->load->database();
		$query = $this->db->query("SELECT userid, username, email, roleid FROM tUser ORDER BY userid");
		$result = $query->result();
		$this->db->close();
		return $result;
	}
	
	// view selected user for edited
	function editUserField($userName)
	{
		$this->load->database();
		$query = $this->db->query("SELECT userid, username, password, email, roleid, isLogin FROM tUser WHERE username = '$userName'");
		$result = $query->result();
		$this->db->close();
		return $result;
	}
	
	// edting data
	function editData($tableName, $aData, $id)
	{
		$this->load->database();
		$this->db->where('userid', $id);
		$this->db->update($tableName, $aData);
		$this->db->close();
	}
	
	// for deleting data
	function deleteData($tableName, $id)
	{
		$this->load->database();
		$this->db->where('userid', $id);
		$this->db->delete($tableName);
		$this->db->close();
	}
	
	// view main menu and access 
	function menuAccessTable()
	{
		$this->load->database();
		$query = $this->db->query("SELECT ta.menuid, ta.menuname AS menu, tb.menuname AS access FROM tmenu ta
                                           LEFT JOIN tmenu tb
                                           ON tb.menuparent = ta.menuid
                                           WHERE tb.menuparent <> 0");
		$result = $query->result();
		$this->db->close();
		return $result;
	}
	
	// Parsing this value into view as hidden value for check all function in js 
	function countMenuTableRow()
	{
		$this->load->database();
		$query = $this->db->query("SELECT COUNT(*)  FROM tMenu 
                                           WHERE menuparent <> 0");
		$result = $query->num_rows();
		$this->db->close();
		return $result;
	}
	
	
}
?>