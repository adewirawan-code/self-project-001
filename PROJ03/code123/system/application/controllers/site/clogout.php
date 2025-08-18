<?php
class Clogout extends Controller {
	function index() {
		$this->load->library('session');	// loading session library
		
		$this->session->sess_destroy();
		$data['title'] = "You've been successfully logout";
		$data['bodyMessage'] = "Thank you for visiting";
		$this->load->view('main/vlogout', $data);
	}
}
?>