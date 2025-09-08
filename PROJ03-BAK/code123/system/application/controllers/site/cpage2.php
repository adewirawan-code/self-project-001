<?php
class Cpage2 extends Controller {
	function index()
	{
		$this->load->model('validateLogin');
		$this->load->library('session');
		
		$strUserName = $this->session->userdata('sessionName');
		$page2MenuLock = 22;
		$generateMenu = $this->validateLogin->getMenu($strUserName);
		$generateAccess = $this->validateLogin->getAccess($strUserName, $page2MenuLock);

		$data['menu'] =  $generateMenu;
		$data['access'] = $generateAccess;
		$this->load->view('main/vpage2', $data);
	}
}
?>