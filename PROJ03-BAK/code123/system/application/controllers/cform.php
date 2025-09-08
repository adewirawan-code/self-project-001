<?php
class Cform extends Controller{
	function index()
	{
		$this->loadView();	
	}
	
	function loadView()
	{
		$this->load->library('session');
		$this->load->helper(array('form', 'url'));
		$this->load->library('form_validation');

		/* HEREDOC : !NOTICE if you have a multiple button with different process in it
		 * you can use this kind of command below, added with if or switch object in PHP.
		 * Each of button value will received into this form controller only clicked button
		 * NICE....NICE
		echo $this->input->post('btnSubmit');
		echo $this->input->post('btnTest');
		*/
		
		$rules['userName'] = "trim|required";
		$rules['password'] = "trim|required";
		$this->form_validation->set_rules($rules);

		if($this->form_validation->run() == TRUE)
		{
			$strUserName = $this->input->post('txtUserName');
			$strPassword = $this->input->post('txtPassword');

			$this->load->model('validateLogin');
				
			$boolValidation = $this->validateLogin->getLogin($strUserName, $strPassword);
			$generateMenu = $this->validateLogin->getMenu($strUserName);
				
			if($boolValidation ==  TRUE)
			{
				$data['title'] = 'Main Page';
				$data['session_name'] = $this->session->set_userdata('sessionName',$strUserName);
				$data['menu'] =  $generateMenu;
				//$data['leftframe'] = $this->load->view('main/leftFrame', $data);
				//$data['conctentframe'] = $this->load->view('main/bigFrame');
				$data['css'] = 'css/style.css';
				$data['img'] = array('home' => 'img/home.jpg', 'mail' => 'img/mail.jpg', 'secure' => 'img/secure.jpg');
				$this->load->view('main/vcorporate', $data);
			}
			else
			{
				$msg['errMsg'] = "Your credential is invalid, please ask your administrator";
				$this->load->view('login', $msg);
			}
		}
	}
}

?>