<?php

	$db_host = "localhost";
	$db_username = "root";
	$db_password = "";
	$db_name = "video";
	
	$conn = mysqli_connect($db_host,$db_username,$db_password,$db_name);
	
	if(!$conn){
		die("Connection Failed:" . mysqli_error());
	}
	
	if(isset($_POST['save'])){
	
	$wname = $_POST['wname'];
	$account = $_POST['account'];
	$password = $_POST['password'];
	$phone = $_POST['phone'];
	$email = $_POST['email'];
	$unit = $_POST['unit'];
	$lineid = $_POST['lineid'];
	
	$query = "INSERT INTO logindata(Name,Account,Password,Phone,Email,Unit,LineID) VALUES('$wname','$account','$password','$phone','$email','$unit','$lineid')";
	
	$result = mysqli_query($conn,$query);
	
	if($result){
		echo "<script>alert('已成功註冊此帳號')</script>";
	}else{
		echo "<script>alert('註冊此帳號失敗')</script>";
	}
	mysqli_close($conn);
	
	exec( 'sendmail.exe');
	
}
?>


<html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>異常現象智動辨識通報系統</title>
<link href="css/aboutPageStyle.css" rel="stylesheet" type="text/css">
<script src="https://kit.fontawesome.com/a54d2cbf95.js"></script>
<!--The following script tag downloads a font from the Adobe Edge Web Fonts server for use within the web page. We recommend that you do not modify it.-->
<script>var __adobewebfontsappname__="dreamweaver"</script>
<script src="http://use.edgefonts.net/montserrat:n4:default;source-sans-pro:n2:default.js" type="text/javascript"></script>
</head>

<body>
<!-- Header content -->
<header>
  <div class="profileLogo" id="profileLogo"> 
    <!-- Profile logo. Add a img tag in place of <span>. -->
    <!-- <img src="logoImage.png" alt="sample logo"> -->
	<img src="img/logo_font.gif" alt="logo" style="width:92%; margin-top:15%;margin-bottom:13%;">
	<input type="button" value="進入探索" name="進入探索" onclick="location.href='#start'" style="font-size:18pt;font-weight:700;">
	<span class="stretch"></span>
	<input type="button" value="進入註冊" name="進入註冊" onclick="location.href='regis.html'" style="font-size:18pt;font-weight:700;">
	
  </div>

  <!-- Identity details -->
 
</header>
<!-- content -->
<section class="mainContent" id="start"> 
		<br>
		<hr>
		<input type="button" value="關於我們" name="關於我們" onclick="location.href='#aboutus'">
		<span class="stretch"></span>
		<input type="button" value="系統介紹大綱" name="系統介紹大綱" onclick="location.href='#intro1'">
		<span class="stretch"></span>
		<input type="button" value="系統介紹" name="系統介紹" onclick="location.href='#intro2'">
		<span class="stretch"></span>
		<input type="button" value="如何下載" name="如何下載" onclick="location.href='#dw'">
		<span class="stretch"></span>
		<input type="button" value="聯絡我們" name="聯絡我們" onclick="location.href='#contact'">
		
  <!-- Previous experience details -->
  <section class="section2" id="intro1">
    <h2 class="sectionTitle">異常現象智動辨識通報系統</h2>
    <hr class="sectionTitleRule">
    <hr class="sectionTitleRule2">
    <!-- First Title & company details  -->
    <article class="section2Content">
      <h2 class="sectionContentTitle" >系統介紹主要大綱</h2>
      <h3 class="sectionContentSubTitle">開發至今2021.02~</h3>
      <p class="sectionContent"> 本系統透過影像處理、電腦視覺、及機器學習等方法的整合應用，對監視器所傳送進來的即時串流視訊資料，進行分析，判斷出場景中的現況是否出現非正常的情況，如有非正常的情況出現，再將非正常情況的結果，即時通報給相關人員，以提醒相關人員做二次確認，再決定是否需要出動人力；如此便能有效運用現有的資訊，啟動事先防範機制，降低悲劇的發生率。
	  <div class="rwd_slider_container_wrapper">
			  <div class="rwd_slider_container">
				<div class="slider_container" >
				  <div>
					<img src="img/i1.png" alt="pure css slider" width="600" height="550" />
				  </div>
				  <div>
					<img src="img/i2.png" alt="pure css slider" width="600" height="550" />
				  </div>
				  <div>
					<img src="img/i3.png" alt="pure css slider" width="600" height="550" />
				  </div>
				  <div>
					<img src="img/i4.jpg" alt="pure css slider" width="600" height="550" />
				  </div>
				  <div>
					<img src="img/i5.png" alt="pure css slider" width="600" height="550" />
				  </div>
				</div><!-- end of .pure_slider_container -->
			  </div><!-- end of .embed-responsive -->
		</div></p>
    </article>
    <!-- Second Title & company details  -->
    
    <!-- Replicate the above Div block to add more title and company details --> 
  </section>
	<section class="section3" id="intro2">
    <h2 class="sectionTitle">系統介紹</h2>
    <hr class="sectionTitleRule">
    <hr class="sectionTitleRule2">
    <!-- First Title & company details  -->
    <article class="section3Content">
		  <br>
      <h2 class="sectionContentTitle" style="font-size: 24px; color: #61645C;">系統主要功能</h2>
      <p class="sectionContent" align="left">
		  <img src="img/main.png" alt="pure css slider" style="width:92%"/>
		  <br>
		  <br>
		  我們開發的系統主要有三大功能，第一大功能是進行異常行為偵測，包括影視資訊擷取、異常行為分析，第二大功能是條件式查詢視訊資料的回放功能，第三大功能是即時通報，其中包括LINE通報、電腦本機快顯通知。</p>
		  <hr class="sectionTitleRule2">
	<h2 class="sectionContentTitle" style="font-size: 24px; color:#61645C;">系統應用的優點</h2>
		<img src="img/effect.png" alt="effect.png" width="92%"/>
		<br>
		<hr class="sectionTitleRule2">
	<h2 class="sectionContentTitle" style="font-size: 24px; color:#61645C;">系統效益</h2>
		<img src="img/benefit.png" alt="benefit.png" width="92%"/>
		<br>
		<hr class="sectionTitleRule2">
	<h2 class="sectionContentTitle" style="font-size: 24px; color:#61645C;">各家廠牌比較</h2>
		<img src="img/compare.png" alt="compare.gif" width="92%"/>
	
    </article>
    <!-- Second Title & company details  -->
    
    <!-- Replicate the above Div block to add more title and company details --> 
  </section>
  <!-- Links to expore your past projects and download your CV -->
	<section class="section4" id="dw">
    <h2 class="sectionTitle">如何下載</h2>
    <hr class="sectionTitleRule">
    <hr class="sectionTitleRule2">
    <!-- First Title & company details  -->
    <article class="section4Content" >
      <h2 class="sectionContentTitle">系統下載</h2>
      
      <p class="sectionContent"><img src="img/dw.png" alt="dw" width="92%"/>
</p>

    </article>
    <!-- Second Title & company details  -->
    
    <!-- Replicate the above Div block to add more title and company details --> 
  </section>
  
  <section class="section5" id="aboutus">
    <h2 class="sectionTitle">關於我們</h2>
    <hr class="sectionTitleRule">
    <hr class="sectionTitleRule2">
    <!-- First Title & company details  -->
    <article class="section5Content" >
      <h2 class="sectionContentTitle">系統開發者</h2>
      <div class="profilePhoto"> 
		<!-- Profile photo --> 
		<img src="img/team.jpg" alt="teamphoto" width="259" height="259" style="border-radius: 80%";> </div>
      <p class="sectionContent">是由一群樂於助人、關心社會維護的大學生所研發的系統，成員有董延星、郭毓萱、黃翠、林承翰、曹宏瑋(從左至右)，我們相信該系統能帶給使用者家人的感覺，像個安心的存在，隨時隨地守護著你們以及我們的家園。</p>
		  <!-- Links to Social network accounts -->

    </article>
    <!-- Second Title & company details  -->
    
    <!-- Replicate the above Div block to add more title and company details --> 
  </section>
  <!-- Contact details -->
  <section class="section1" id="contact">
    <h2 class="sectionTitle">聯絡方式</h2>
    <hr class="sectionTitleRule">
    <hr class="sectionTitleRule2">
    <div class="section1Content">
      <p><span>Email :</span> GTopic2021Abnormal@gmail.com</p>
      <p><span>Website :</span> www.shu.edu.tw</p>
      <p><span>Phone :</span> 02 2236 8225</p>
      <p><span>Address :</span> 116台北市文山區木柵路一段17巷1號</p>
    </div>
  </section>
  
	

</section>
<footer>
  <hr>
  <p class="footerDisclaimer">2019  Copyrights - <span>All Rights Reserved</span></p>
  <p class="footerNote">世新大學資訊管理系 - <span>Email me</span></p>
</footer>
	
<a href="#" class="to-top">
    <i class="fas fa-chevron-up"></i>
  </a>

  <script src="main.js"></script>
  
</body>
</html>



