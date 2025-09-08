<?php

class Welcome extends Controller {

	function Welcome()
	{
		parent::Controller();
	}

	function index()
	{
		$logo['img'] = array('src' => 'img/avatar650258_1.gif','style' => 'float:left;margin-right:10px;');
		$logo['errMsg'] = 'Please provide your credential';
		$this->load->view('login', $logo);
	}
}

/* End of file welcome.php */
/* Location: ./system/application/controllers/welcome.php */