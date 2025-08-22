/*	JR: Function used for triming space character at the begin and end of string 	*/
function trimLR (_str) {
		var	_str = _str.replace(/^\s\s*/, ''),
				ws = /\s/,
				i = _str.length;
		while (ws.test(_str.charAt(--i)));
		return _str.slice(0, i + 1);
}

/* JR: Function used for redirecting page */
function redirect (_url) { location = _url; }

/* JR: Function used for redirecting page with _top target */
function redirectTop (_url) { window.parent.location.href = _url; }

/* JR: Function used for setting focus by id */
function setFocus (_id) { document.getElementById(_id).focus();	}
	
/* JR: Function used for setting block by id */
function setBlock (_id) {
		document.getElementById(_id).focus();			
		document.getElementById(_id).select();			
}

/* 
	JR: Function used for comparing 2 dates which following rules :
			1. max till date is yesterday
			2. from date should not bigger than till date
*/
function CompareDate (_dateFromId, _dateTillId)	{
		
		// JR: local variables
		var _valid = true;
		var _message = "";
	
		// JR: retreving data
		var _str1  = document.getElementById(_dateFromId).value;
		var _str2  = document.getElementById(_dateTillId).value;
		
		// JR: parsing date
		var _dt1   = parseInt(_str1.substring(0,2),10);
		var _mon1  = parseInt(_str1.substring(3,5),10) - 1;
		var _yr1   = parseInt(_str1.substring(6,10),10);
		
		var _dt2   = parseInt(_str2.substring(0,2),10);
		var _mon2  = parseInt(_str2.substring(3,5),10) - 1;
		var _yr2   = parseInt(_str2.substring(6,10),10);
		
		// JR: creating javascript date object for comparison
		var _dateFrom = new Date(_yr1, _mon1, _dt1);
		var _dateTill = new Date(_yr2, _mon2, _dt2);
		var _today 	 = new Date();
		
		_today.setHours(0);
		_today.setMinutes(0);
		_today.setSeconds(0);
		_today.setMilliseconds(0);
		
		// JR: comparing dates
		if (_dateTill >= _today) {	
				_message = "* Maximun Till Date is yesterday.		\n";	
		}				
		
		if (_dateFrom > _dateTill) {	
				_message  = _message + "* From Date should not bigger than Till Date.	\n";	
		} 
		
		if (_message != "") _valid = _message;
		else _valid = true;
				
		// JR: returning value
		return _valid;

}

function checkNumeric(e) {
	  if( (e.keyCode >= 48 && e.keyCode <= 57) 	// digit
	  		|| e.keyCode == 8 	// backspace
				|| e.keyCode == 9 	// tab
				|| e.keyCode == 26	// left
				|| e.keyCode == 27	// right
			)	{
				valid = true; 
	  } else {
				valid = false;
	  }
	  
	  return valid;
	}