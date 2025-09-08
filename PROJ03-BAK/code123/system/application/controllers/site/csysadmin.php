<?php
class Csysadmin extends Controller {
	function index()
	{
		list($generateMenu, $generateAccess, $generateRoleName, $generateUserTable, $tableRole) = $this->basicLoads();

		$data['menu'] =  $generateMenu;
		$data['access'] = $generateAccess;
		$data['title'] = 'System Administration';
		$this->load->view('main/vsysadmin', $data);
	}
	
	function loadUser($msg)
	{
		list($generateMenu, $generateAccess, $generateRoleName, $generateUserTable, $tableRole) = $this->basicLoads();

		$data['menu'] = $generateMenu;
		$data['access'] = $generateAccess;
		$data['title'] = 'User Management';
		$data['genRoleName'] = $generateRoleName;
		$data['msg'] = $msg;
		$data['userTable'] = $generateUserTable;
		$this->load->view('main/sysadmin/vuser', $data);	
		
		
	}
	
	// load user page for first time, withno messages included, this is when user click on User sub menu access
	function user()
	{
		$msg = ''; // no messages
		$this->loadUser($msg);
	}
	
	
	function grole()
	{
		list($generateMenu, $generateAccess, $generateRoleName, $generateUserTable, $tableRole, $hMenuRowCount) = $this->basicLoads();

		$data['menu'] =  $generateMenu;
		$data['access'] = $generateAccess;
		$data['title'] = 'Group Role Management';
		$data['msg'] = '';
		$data['tableRole'] = $tableRole;
		$data['hiddenRow'] = $hMenuRowCount;
		$this->load->view('main/sysadmin/vrole', $data);
	}
	
	// When user click on Submit button
	function submit()
	{
		try
		{
			$this->load->model('userAdmin');
			
			$txtUserName = $this->input->post('txtUserName');
			$txtPassword = sha1($this->input->post('txtPassword'));
			$roleName = $this->input->post('roleName');
			$txtEmail = $this->input->post('txtemail');
			
			$data = array (
					'userid' => '',
					'username' => $txtUserName,
					'password' => $txtPassword,
					'roleid'=> $roleName,
					'email' => $txtEmail);
			$_checkUserName = $this->checkDataUser($txtUserName);
			
			if ($_checkUserName == 1)
			{
				$msg = "User : $txtUserName already exist";
				$this->loadUser($msg);
			}
			else
			{
				
				$this->userAdmin->insertData('tUser', $data);
				$msg = "User : $txtUserName has been successfully submitted";
				$this->loadUser($msg);
			}
		}
		catch (Exception $msg)
		{
			$this->loadUser($msg);
		}
		
	}
	
	// Basic loading for all function
	private function basicLoads()
	{
		$this->load->model('validateLogin');   // Load modeler file validateLogin
		$this->load->model('userAdmin');       // Load modeler file userAdmin
		$this->load->library('session');       // Load library for session
		
		$strUserName = $this->session->userdata('sessionName');    // Getting session name as needed
		$page2MenuLock = 10;  // ID for this (vuser) page
		$generateMenu = $this->validateLogin->getMenu($strUserName);     // Generating main header menu
		$generateAccess = $this->validateLogin->getAccess($strUserName, $page2MenuLock);  // Generating sub menu access base on header menu
		$generateRoleName = $this->userAdmin->generateUserRole();	 // Generarting rolename values from taccess
		$generateUserTable = $this->userAdmin->generateUserTable();      // Generating user table into view
		$tableRole = $this->userAdmin->menuAccessTable();                // Genarating role table into view
		$hMenuRowCount = $this->userAdmin->countMenuTableRow();          // Generating sum of row in menu table
		return array($generateMenu,
			     $generateAccess,
			     $generateRoleName,
			     $generateUserTable,
			     $tableRole,
			     $hMenuRowCount
			     );
	}
	
	// Check if existing username is already exist in table
	private function checkDataUser($strUserName)
	{		
		$this->load->model('userAdmin');
		$checkUserName = $this->userAdmin->checkUserName($strUserName);   // Accessing modeler userAdmin
		
		return $checkUserName; // returning num_rows values to controller
	}
	
	function editUser($strUserName)
	{
		
		$this->load->model('userAdmin');       // Load modeler file userAdmin
		list($generateMenu, $generateAccess, $generateRoleName, $generateUserTable, $tableRole) = $this->basicLoads();
		
		$editUserField = $this->userAdmin->editUserField($strUserName);
		$data['menu'] = $generateMenu;
		$data['access'] = $generateAccess;
		$data['title'] = 'User Management';
		$data['genRoleName'] = $generateRoleName;
		$data['userTable'] = $generateUserTable;
		$data['userfield'] = $editUserField;
		$this->load->view('main/sysadmin/vedituser', $data);
	}
	
	function edit()
	{
		$editButton = $this->input->post('btnEdit');
		$deleteButton = $this->input->post('btnDelete');
		
		$hitButton = array($editButton, $deleteButton);
		
		$txtUserId = $this->input->post('txtUserID');
		$txtUserName = $this->input->post('txtUserName');		
		$roleName = $this->input->post('roleName');
		$txtEmail = $this->input->post('txtemail');
		$txtIsActivated = $this->input->post('isActivated');
		
		$this->load->model('userAdmin');
		
		foreach($hitButton as $item)
		{
			switch ($item)
			{
				case 'Edit' :
					$data = array (
						'userid' => $txtUserId,
						'username' => $txtUserName,
						'roleid'=> $roleName,
						'email' => $txtEmail,
						'isLogin' => $txtIsActivated);
					$this->userAdmin->editData('tUser', $data, $txtUserId);
					$msg = 'Edit : '.$txtUserName.' is successully committed';
					$this->loadUser($msg);
					break;
				case 'Delete' :
					$this->userAdmin->deleteData('tUser', $txtUserId);
					$msg = 'Deleted : '.$txtUserName.' is successully committed';
					$this->loadUser($msg);
					break;
			}
		}
		
	}
	
}
?>