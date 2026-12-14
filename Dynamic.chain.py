//////////////////////////////////////////////
//
// owner : Sandeep Betharia
// DOC	  : 10-Oct-2008 
// description : Will make the selected curves Dynamic using maya hair dynamics. 
//		   It will create the fk jnts and assign ctrls to it.
// usage :	Enter name for hairSystem. 
//		Select the curves to make dynamic.
//		Keep Rebuild Curve checked. (recommended)
//		Enter the no. of Dyn joints. 
//		Enter the no. of Ctrls. 
//		Set the Ctrl Scale.
//		Choose L or R. (Default L,but in case u want mirror action choose R).
//		Select the ctrl name to add attr to. (optional) 
//		Dynamatize.
//		WILL NOT WORK WITH CURVES THAT ARE MORE THAN 3 DEGREES.
//		
//		For Maya versions 8.0 and above.
//
// credits : modified the zeroOut & jointOrient algorithm by m.comet to fit in my setup. Thankyou !!
//
// Updates -
// 9-Mar-2009
// Added functionality to Manually orient the joint chains for accuracy.
//////////////////////////////////////////////


global proc sbDynamatize()
{	
	if (`windowPref -q -ex sbDynamatize`) windowPref -r sbDynamatize;
	if(`window -q -ex sbDynamatize`) deleteUI sbDynamatize;
	window -w 217 -h 347 -s 0 sbDynamatize;
	formLayout myui;
	text -fn boldLabelFont -en 0 -label "by Sandeep Betharia" "txtsb" ;
	textScrollList -w 100 -h 175 tslhs;
	textScrollList -w 100 -h 50 tslcrvs;
	textScrollList -w 100 -h 175 tslfoll;
	textScrollList -w 100 -h 175 tslic;
	textScrollList -w 100 -h 175 tsloc;
	textScrollList -w 100 -h 175 tsldsj;
	textScrollList -w 100 -h 175 tsldej;
	textScrollList -w 100 -h 175 tslfsj;
	textScrollList -w 100 -h 175 tslfej;
	text -label "ctrl >" txtctl;
	text -label "scale >" txtscl;
	floatField -min 0 -max 50 -pre 2 -v 0.5 -w 30 "fField1" ;
	button -c sbselattr -label "< Sel Ctrl" -height 20 "btnattr" ;
	textField -ed 0 -width 110 -text "Ctrl_to_add_Attr" "txtfattr" ;
	text -label "hairsys" txths;
	text -label "curves" txtcrvs;
	text -label "follicles" txtfoll;
	text -label "input crvs" txtic;
	text -label "output crvs" txtoc;
	text -label "dyn start jnt" txtdsj;
	text -label "dyn end jnt" txtdej;
	text -label "fk start jnt" txtfsj;
	text -label "fk end jnt" txtfej;
	checkBox -label "Stretch" -width 100 -v 0 -en 0 "cbstretch" ;
	button -c sbmakedyn -label "Dynamatize" -width 150 "btndyn" ;
	checkBox -label "Rebuild Curve" -width 100 -v 1 "cbrebuild" ;
	intField -v 4 -width 30 "intField2" ;
	text -label "No. of Fk controllers :" "txtfkc" ;
	intField -v 8 -width 30 "intField1" ;
	text -label "No. of dynamic joints :" "txtdynj" ;
	radioButtonGrp -l "" -nrb 2 -la2 "L" "R" -sl 1 -cw3 15 30 30 rbgOri ;
	textField -width 110 -text "Enter_Name" "txtfcrv" ;
	button -c sbcrvs -label "< Sel Curves" -height 20 "btncrv" ;
	radioButtonGrp -on1 "button -e -l Dynamatize btndyn" -on2 "button -e -l Create_Dyn_and_Fk_Jnts btndyn" -l "Orientation" -nrb 2 -la2 "Auto" "Manual" -sl 1 -cw3 60 50 60 rbgman ;
	button -c sbcont -en 0 -label "Dynamatize" -width 150 "btndyn2" ;
	button -c sbDynamatize -label "Refresh" -width 45 -h 48 "btnreset" ;
	
	formLayout -e
		-af "btnreset" "left" 158
		-af "btnreset" "top" 236
		-af "rbgman" "left" 16
		-af "rbgman" "top" 210
		-af "txtsb" "left" 16
		-af "txtsb" "top" 290
		-af "txtsb" "right" 0
		-af "btndyn" "left" 10
		-af "btndyn" "top" 236
		-af "btndyn" "right" 56
		-af "btndyn2" "right" 56
		-af "btndyn2" "left" 10
		-af "btndyn2" "top" 262
		-af "txtfattr" "left" 16
		-af "txtfattr" "top" 175
		-af "btnattr" "left" 135
		-af "btnattr" "top" 177
		-af "txtctl" "left" 134
		-af "txtctl" "top" 64
		-af "txtscl" "left" 123
		-af "txtscl" "top" 77
		-af "cbstretch" "left" 130
		-af "cbstretch" "top" 95
		-af "cbrebuild" "left" 16
		-af "cbrebuild" "top" 95
		-af "intField2" "left" 160
		-af "intField2" "top" 142
		-af "txtfkc" "left" 16
		-af "txtfkc" "top" 142
		-af "intField1" "left" 160
		-af "intField1" "top" 110
		-af "fField1" "left" 160
		-af "fField1" "top" 67		
		-af "txtdynj" "left" 16
		-af "txtdynj" "top" 113
		-af "txtfcrv" "left" 16
		-af "txtfcrv" "top" 10
		-af "rbgOri" "top" 14
		-af "rbgOri" "left" 122
		-af "rbgOri" "right" 5
		-af "btncrv" "left" 125
		-af "btncrv" "top" 40
		-af "tslhs" "left" 260
		-af "tslhs" "top" 16
		-af "tslcrvs" "left" 16
		-af "tslcrvs" "top" 40
		-af "tslfoll" "left" 560
		-af "tslfoll" "top" 16
		-af "tslic" "left" 700
		-af "tslic" "top" 16
		-af "tsloc" "left" 860
		-af "tsloc" "top" 16
		-af "tsldsj" "left" 1000
		-af "tsldsj" "top" 16
		-af "tsldej" "left" 1160
		-af "tsldej" "top" 16
		-af "tslfsj" "left" 1300
		-af "tslfsj" "top" 16
		-af "tslfej" "left" 1460
		-af "tslfej" "top" 16
		-af "txths" "left" 260
		-af "txths" "top" 3
		-af "txtcrvs" "left" 400
		-af "txtcrvs" "top" 3
		-af "txtfoll" "left" 560
		-af "txtfoll" "top" 3
		-af "txtic" "left" 700
		-af "txtic" "top" 3
		-af "txtoc" "left" 860
		-af "txtoc" "top" 3
		-af "txtdsj" "left" 1000
		-af "txtdsj" "top" 3
		-af "txtdej" "left" 1160
		-af "txtdej" "top" 3
		-af "txtfsj" "left" 1300
		-af "txtfsj" "top" 3
		-af "txtfej" "left" 1460
		-af "txtfej" "top" 3 
		myui;
	showWindow sbDynamatize;
}
sbDynamatize;


global proc sbmakedyn()
{
	textScrollList -e -ra tslhs; 
	textScrollList -e -ra tslfoll;
	textScrollList -e -ra tslic;
	textScrollList -e -ra tsloc;
	textScrollList -e -ra tsldsj;
	textScrollList -e -ra tsldej;
	textScrollList -e -ra tslfsj;
	textScrollList -e -ra tslfej;
	string $crvs[]=`textScrollList -q -ai tslcrvs`;
	string $hsname=`textField -q -tx txtfcrv`;
	select $crvs;
	makeCurvesDynamicHairs 1 0 1;
	string $hsys[]=`ls -sl`; //
	$hsys[0]=`rename $hsys[0] ($hsname+"_hairSystemShape")`;
	string $hsyst[]=`pickWalk -d up $hsys[0]`;
	$hsyst[0]=`rename $hsyst[0] ($hsname+"_hairSys")`;
	setAttr ($hsys[0]+".visibility") 0;
	
	textScrollList -e -a $hsys[0] tslhs;
	sbaddatt;
	
	global string $follt[];
	$follt=`listConnections -type "follicle" $hsys[0]`;
	
	global string $allfoll[]; 
	$allfoll = stringArrayRemoveDuplicates($follt);
	string $folls[];
	string $ocs[]; string $outc[];
	string $ics[]; string $inputc[];
	
	for ($ii=0;$ii<`size($allfoll)`;$ii++)
	{
		string $folli[]=`pickWalk -d down $allfoll[$ii]`;
		$folls[$ii]=$folli[0]; //
		textScrollList -e -a $folls[$ii] tslfoll;
	}
	
	for ($ij=0;$ij<`size($allfoll)`;$ij++)
	{
		$ocs=`listConnections -type "nurbsCurve" ($folls[$ij]+".outCurve")`;
		$outc[$ij]=$ocs[0]; //
		textScrollList -e -a $outc[$ij] tsloc;
	}
	
	for ($ik=0;$ik<`size($allfoll)`;$ik++)
	{
		$ics=`listConnections -type "nurbsCurve" ($folls[$ik]+".startPosition")`;
		$inputc[$ik]=$ics[0]; //
		textScrollList -e -a $inputc[$ik] tslic;
	}
	
	for ($il=0;$il<`size($allfoll)`;$il++)
	{
		setAttr ($folls[$il]+".pointLock") 1;
	}
	
	global string $follg[];
	$follg=`pickWalk -d up $follt[0]`;
	
	global string $ocg[];
	$ocg=`pickWalk -d up $outc[0]`;
	
	int $nob=`intField -q -v intField1`;
	int $nofk=`intField -q -v intField2`;
	
	int $rbc=`checkBox -q -v cbrebuild`;
	sbBOCrv ($nob,$rbc,1);
	sbBOCrv ($nofk,0,0);
	sbori;
	
	int $am=`radioButtonGrp -q -sl rbgman`;
	if ($am==1) sbcont;
	if ($am==2)
	{
		button -e -en 0 btndyn;
		button -e -en 1 btndyn2;
	}
}


global proc sbcont()
{
	string $hsyst[]=`textScrollList -q -ai tslhs`;
	string $hsys[]=$hsyst;
	string $folli[]=`textScrollList -q -ai tslic`;
	string $dsj[]=`textScrollList -q -ai tsldsj`;
	string $dej[]=`textScrollList -q -ai tsldej`;
	string $oc[]=`textScrollList -q -ai tsloc`;
	string $crvs[]=`textScrollList -q -ai tslcrvs`;
	string $ic[]=`textScrollList -q -ai tslic`;
	string $fsj[]=`textScrollList -q -ai tslfsj`;
	string $fej[]=`textScrollList -q -ai tslfej`;
	string $ikH[];
	string $cntrls[];
	string $grpoc=`group -em -n ($hsyst[0]+"_OC_Grp")`;
	global string $allfoll[]; 
	global string $follt[];
	global string $follg[];
	global string $ocg[];
	
	for ($j=0;$j<`size($folli)`;$j++)
	{
		string $ikHn[]=`ikHandle -n ("ikHSpl_"+$crvs[$j]) -sol ikSplineSolver -c $oc[$j] -ccv 0 -pcv 0 -sj $dsj[$j] -ee $dej[$j]`;
		$ikH[$j]=$ikHn[0];
		parent $oc[$j] $grpoc;
		rename $oc[$j] ($crvs[$j]+"_OC");
	}
	
	string $fkjnts[];
	int $fkjs=`intField -q -v intField2`;
	float $csize=`floatField -q -v fField1`;	
	
	for ($k=0;$k<`size($fsj)`;$k++)
	{	
		select -hi $fsj[$k];
		setAttr ($fsj[$k]+".overrideEnabled") 1;
		setAttr ($fsj[$k]+".overrideLevelOfDetail") 1;
		
		$fkjnts=`ls -sl`;  int $fkj=size($fkjnts);
		select -af $ic[$k];
		skinCluster;
		
		for ($l=0;$l<($fkj-1);$l++)
		{
			string $ctrls[]=`circle -c 0 0 0 -nr 0 1 0 -sw 360 -r $csize -d 3 -ut 0 -tol 0.01 -s 8 -ch 1`;
			delete -ch $ctrls[0];
			$cntrls[$l]=$ctrls[0];
			string $ctrlsh[]=`pickWalk -d down $cntrls[$l]`;
			parent $cntrls[$l] $fkjnts[$l];
			setAttr ($cntrls[$l]+".translate") 0 0 0;
			setAttr ($cntrls[$l]+".rotate") 0 0 0;
			parent -r -s $ctrlsh[0] $fkjnts[$l]; delete $cntrls[$l];
			setAttr ($ctrlsh[0]+".overrideEnabled") 1;
			setAttr ($ctrlsh[0] + ".overrideColor") 22 ;
		}
		select $fkjnts;
		ZeroOut "";
		for ($m=0;$m<$fkj;$m++)
		{
			sblock ($fkjnts[$m] , { "scale" , "visibility" , "radius" }) ;
			string $pwfkj[]=`pickWalk -d up $fkjnts[$m]`;
			sblock ($pwfkj[0] , {"translate" , "rotate" , "scale" , "visibility"}) ;
		}
	}
	
	string $grph=`group -em -n ($hsyst[0]+"_Grp")`;
	string $grpic=`group -em -n ($hsyst[0]+"_IC_Grp")`;
	string $grpikh=`group -em -n ($hsyst[0]+"_IK_Grp")`;
	string $grpdj=`group -em -n ($hsyst[0]+"_DynJ_Grp")`;
	string $grpfj=`group -em -n ($hsyst[0]+"_Fk_Ctrl_Grp")`;
	string $grpfol=`group -em -n ($hsyst[0]+"_Follicle_Grp")`;
	string $grpxtr=`group -em -n ($hsyst[0]+"_Extras_Grp")`;
	setAttr ($grpxtr+".visibility") 0;
	
	parent $grpic $grpfol $grpdj $grpoc $grpfj $grpxtr $grpikh $grph;
	parent $grpic $grpfol $grpoc $grpikh $grpxtr;
	string $hs[]=`pickWalk -d up $hsys[0]`;
	parent $hs[0] $grph;
	string $fsjg[];
	int $loop=`size($allfoll)`;
	for ($im=0;$im<$loop;$im++)
	{
		parent $ikH[$im] $grpikh;
		parent $ic[$im] $grpic;
		parent $dsj[$im] $grpdj;
		$fsjg=`pickWalk -d up $fsj[$im]`; parent $fsjg[0] $grpfj; // 
		parent $follt[$im] $grpfol;  rename $follt[$im] ($hsyst[0]+"_"+$follt[$im]);
		
	}
	delete $follg[0] $ocg[0];
	print "Done";
}





global proc sbBOCrv( int $numBones, int $rebuildCurve, int $addSplineIK)
{
	string $curves[]; 
	$curves = `textScrollList -q -ai tslcrvs`;
	int $spanz=`intField -q -v intField1`;
	
	for ($curve in $curves)
	{
		if ($rebuildCurve)
		{
			rebuildCurve -ch 0 
				-replaceOriginal 1 
				-rebuildType 0 
				-endKnots 1 
				-keepRange 0 
				-keepControlPoints 0 
				-keepEndPoints 1 
				-keepTangents 0            
				-spans $spanz
				-degree 3 
				-tolerance 0.01 
				$curve;
		}
		
		select -clear;
		string $curveInfo = `pointOnCurve -constructionHistory 1 $curve`;
		setAttr ($curveInfo + ".turnOnPercentage") 1;
		
		int $i = 0;
		string $joints[];
		for ($i; $i<=$numBones; $i++)
		{
			float $parameter = $i * (1.0/$numBones);
			setAttr ($curveInfo + ".parameter") $parameter;
			float $position[] = getAttr ($curveInfo + ".position");
			if ($addSplineIK) 
			{
				$joints[$i] = `joint -n ($curve+"_"+$i+"_hair") -position $position[0] $position[1] $position[2]`;
			} 
			else 
			{
				$joints[$i] = `joint -n ($curve+"_"+$i+"_Ctrl") -position $position[0] $position[1] $position[2]`;
			}
		}
		delete $curveInfo;
		joint -edit	-orientJoint yzx $joints;
		
		if ($addSplineIK)
		{
			select -replace $joints[0];
			select -toggle $joints[$numBones];
			select -toggle $curve;
			delete `ikHandle -n ("ikHSpl_"+$curves[0]) -solver ikSplineSolver -createCurve false`;
		}
		
		if ($addSplineIK)
		{
			textScrollList -e -a $joints[0] tsldsj; 
			textScrollList -e -a $joints[$numBones] tsldej;
		} 
		else 
		{
			textScrollList -e -a $joints[0] tslfsj; 
			textScrollList -e -a $joints[$numBones] tslfej;
		}
	}
}


global proc sbcrvs()  
{
	string $sl[]=`ls -sl`;
	textScrollList -e -ra tslcrvs; 
	textScrollList -e -ra tslhs; 
	textScrollList -e -ra tslfoll;
	textScrollList -e -ra tslic;
	textScrollList -e -ra tsloc;
	textScrollList -e -ra tsldsj;
	textScrollList -e -ra tsldej;
	textScrollList -e -ra tslfsj;
	textScrollList -e -ra tslfej;
	
	for ($crv in $sl)
	{
		textScrollList -e -a $crv tslcrvs; 
	}
}


global proc sblock(string $NODE , string $ATTRIBUTES[])
{
	for ($ATTRIBUTE in $ATTRIBUTES)
	{
		switch ($ATTRIBUTE)
		{
		case "translate" :
			setAttr -e -lock 1 -keyable 0 ($NODE + ".tx") ;
			setAttr -e -lock 1 -keyable 0 ($NODE + ".ty") ;
			setAttr -e -lock 1 -keyable 0 ($NODE + ".tz") ;
			break ;
		case "rotate" :
			setAttr -e -lock 1 -keyable 0 ($NODE + ".rx") ;
			setAttr -e -lock 1 -keyable 0 ($NODE + ".ry") ;
			setAttr -e -lock 1 -keyable 0 ($NODE + ".rz") ;      
			break ;
		case "scale" :
			setAttr -e -lock 1 -keyable 0 ($NODE + ".sx") ;
			setAttr -e -lock 1 -keyable 0 ($NODE + ".sy") ;
			setAttr -e -lock 1 -keyable 0 ($NODE + ".sz") ;      
			break ;
		case "radius" :
			setAttr -e -lock 1 -keyable 0 ($NODE + ".radi") ;
			setAttr -e -keyable 0  -channelBox false ($NODE + ".radi") ;
			break ;
			
		default :
			setAttr -e -lock 1 -keyable 0 ($NODE + "." + $ATTRIBUTE) ;
			break ;
		}  
	} 
}  


global proc sbori()
{	
	cometJointOrient1;
	string $dsj[]=`textScrollList -q -ai tsldsj`;
	string $fsj[]=`textScrollList -q -ai tslfsj`;
	int $ori=`radioButtonGrp -q -sl rbgOri`;
	select $dsj $fsj; select -hi;
	string $seln[]=`ls -sl`;
	select -cl;
	for ($i=0;$i<`size($seln)`;$i++)
	{
		if (`objectType $seln[$i]`=="joint")
		{
			select -add $seln[$i];
		}
	}
	string $side;
	if ($ori == 1) 
	{
		$side="L_";
		checkBox -e -v 0 cbRevAim1 ;
		checkBox -e -v 1 cbRevUp1 ;
		cJO_orientUI();
	}	
	else if ($ori == 2) 
	{
		$side="R_";
		checkBox -e -v 1 cbRevAim1 ;
		checkBox -e -v 0 cbRevUp1 ;
		cJO_orientUI();
	}
	deleteUI cometJointOrientWin1;
}


global proc sbselattr() 
{
	string $sln[]=`ls -sl`;
	textField -e -tx $sln[0] txtfattr;
}


global proc sbaddatt()
{	
	string $att=`textField -q -tx txtfattr`;
	string $hsn=`textField -q -tx txtfcrv`;
	string $hssn[]=`textScrollList -q -ai tslhs`;
	if (`objExists $att`)
	{
		addAttr -ln $hsn -at bool  $att;
		setAttr ($att+"."+$hsn) 1;
		setAttr -e -keyable true -lock true ($att+"."+$hsn);
		
		addAttr -ln ($hsn+"StartFrame") -at double -dv 1 $att;
		setAttr -e -keyable true ($att+"."+$hsn+"StartFrame");
		
		addAttr -ln ($hsn+"Stiffness") -at double  -min 0 -max 1 -dv 0.4 $att;
		setAttr -e -keyable true ($att+"."+$hsn+"Stiffness");
		
		addAttr -ln ($hsn+"StCrvAtt") -at double  -min 0 -max 1 -dv 0.3 $att;
		setAttr -e -keyable true ($att+"."+$hsn+"StCrvAtt");
		
		connectAttr -f ($att+"."+$hsn+"StartFrame") ($hssn[0]+".startFrame");
		connectAttr -f ($att+"."+$hsn+"Stiffness") ($hssn[0]+".stiffness");
		connectAttr -f ($att+"."+$hsn+"StCrvAtt")	($hssn[0]+".startCurveAttract");
		
		setAttr ($hssn[0]+".attractionDamp") 0.3;
		setAttr ($hssn[0]+".gravity") 0.5;
		setAttr ($hssn[0]+".lengthFlex") 0.1;
	}
}


global proc string[] ZeroOut(string $n)
{
	string $s[];
	string $zeros[] ;
	if ($n=="")
		$s =`ls -sl`;
	else
		$s[0] = $n;
	string $node ;
	for ($node in $s)
	{
		int $len = size($node) ;
		string $Node = $node ;
		string $cap = toupper( substring($node, 1, 1) ) ;
		if ($len > 1)
		{
			string $end = substring($node, 2, $len) ;
			$Node = $cap + $end ;
		}
		else
			$Node = $cap ;
		string $name = ($Node+"_Grp") ;
		int $num=1;
		while (objExists($name)) 
		{
			++$num;
			$name = ($num+$Node+"_Grp") ;
		}
		string $grp = `group -em -w -n $name` ;
		
		string $parents[] = `listRelatives -parent $node` ;
		if (size($parents) > 0)
			parent $grp $parents[0] ;
		string $dupe[] = `duplicate -rr -rc $node `;
		$dupe[0]=`rename $dupe[0] ($node+"_Grp")`;
		ndsSnap($dupe[0], $grp) ;
		delete $dupe ;
		string $parentedNode[0] = `parent $node $grp`;
		$zeros[size($zeros)] = $grp ;
	}
	select -r $s ;
	return $zeros ;
}


global proc animSnap (string $master, string $slave)
{
	string $s[]=`ls -sl`;
	if ($master == "" || $slave == "")
	{
		$master = $s[0] ;
		$slave = $s[1] ;
	}
	string $d[] = `duplicate -rc -rr $slave`;
	$dupeSlave=$d[0];
	snap($master, $dupeSlave) ;
	ndsSnap($dupeSlave, $slave) ;
	delete $dupeSlave;
	select -r $master $slave ;
}




global proc cometJointOrient1()
{
	if (`window -ex cometJointOrientWin1`) deleteUI cometJointOrientWin1;
	window -w 310 -h 256 cometJointOrientWin1;
	formLayout mainForm1 ;
	radioButtonGrp -l "Aim Axis:" -nrb 3 -la3 "X" "Y" "Z" -sl 2 -cw4 80 40 40 40 rbgAim1 ;
	radioButtonGrp -l "Up  Axis:" -nrb 3 -la3 "X" "Y" "Z" -sl 3 -cw4 80 40 40 40 rbgUp1 ;
	checkBox -l "Reverse" -v 0 cbRevAim1 ; checkBox -l "Auto-Guess Up Direction" -v 0 cbAutoDir1; checkBox -l "Reverse" -v 1 cbRevUp1 ;
	floatFieldGrp -nf 3 -label "World Up Dir:" -v1 0.0 -v2 1.0 -v3 0.0 -cw4 80 50 50 50 ffgUpDir1 ;
	button -l "X" -w 20 -c ("floatFieldGrp -e -v1 1.0 -v2 0.0 -v3 0.0 ffgUpDir1; ") -ann ("Auto Set UpDir to X-Axis") btnX1 ;
	button -l "Y" -w 20 -c ("floatFieldGrp -e -v1 0.0 -v2 1.0 -v3 0.0 ffgUpDir1; ") -ann ("Auto Set UpDir to Y-Axis") btnY1 ;
	button -l "Z" -w 20 -c ("floatFieldGrp -e -v1 0.0 -v2 0.0 -v3 1.0 ffgUpDir1; ") -ann ("Auto Set UpDir to Z-Axis") btnZ1 ;
	formLayout -e -af rbgAim1 "left" 0 -af rbgAim1 "right" 0 -af rbgAim1 "top" 0 -af rbgAim1 "bottom" 0 -af cbRevAim1 "left" 0 
		-af cbRevAim1 "right" 0 -af cbRevAim1 "top" 0 -af cbRevAim1 "bottom" 0 -af cbAutoDir1"left" 20 -af cbAutoDir1"right" 0
		-af cbAutoDir1"top" 0 -af cbAutoDir1"bottom" 0 -af rbgUp1 "left" 0 -af rbgUp1 "right" 0 -af rbgUp1 "top" 0 -af rbgUp1 "bottom" 0
		-af cbRevUp1 "left" 0 -af cbRevUp1 "right" 0 -af cbRevUp1 "top" 0 -af cbRevUp1 "bottom" 0 -af ffgUpDir1 "left" 0 -af ffgUpDir1 "right" 0
		-af ffgUpDir1 "top" 0 -af ffgUpDir1 "bottom" 0 -af btnX1 "left" 2 -af btnX1 "right" 0 -af btnX1 "top" 0 -af btnX1 "bottom" 0	
		-af btnY1 "left" 2 -af btnY1 "right" 0 -af btnY1 "top" 0 -af btnY1 "bottom" 0 -af btnZ1 "left" 2 -af btnZ1 "right" 0 -af btnZ1 "top" 0 -af btnZ1 "bottom" 0
		mainForm1 ;	//showWindow cometJointOrientWin1;	
}

global proc cJO_orientUI()
{
	int $nAimAxis = `radioButtonGrp -q -sl rbgAim1` ;
	int $nUpAxis = `radioButtonGrp -q -sl rbgUp1` ;
	float $aimAxis[] = {0,0,0} ;
	float $upAxis[] = {0,0,0} ;
	float $revAim = 1.0 ;
	if (`checkBox -q -v cbRevAim1`)
		$revAim = -1.0 ;
	float $revUp = 1.0 ;
	if (`checkBox -q -v cbRevUp1`)
		$revUp = -1.0 ;
	if ($nAimAxis == $nUpAxis)
		warning -sl 0 ("The AIM and UP axis are the same! Orientaiton probably won't work!") ;
	$aimAxis[ ($nAimAxis-1) ] = $revAim ;
	$upAxis[ ($nUpAxis-1) ] = $revUp ;
	float $upDir[3] ;
	$upDir[0] = `floatFieldGrp -q -v1 ffgUpDir1` ;
	$upDir[1] = `floatFieldGrp -q -v2 ffgUpDir1` ;
	$upDir[2] = `floatFieldGrp -q -v3 ffgUpDir1` ;
	int $doAuto = `checkBox -q -v cbAutoDir1` ;
	string $joints[] = `ls -type "joint" -sl` ;
	cJO_orient($joints, $aimAxis, $upAxis, $upDir, $doAuto) ;
}


global proc cJO_orient(string $joints[], float $aimAxis[], float $upAxis[], 
	float $upDir[], int $doAuto)
{
	int $nJnt = size($joints) ;
	int $i;
	vector $prevUp = <<0,0,0>>;
	for ($i=0; $i < $nJnt; ++$i)
	{
		string $childs[] = `listRelatives -children -type "transform" -type "joint" $joints[$i]` ;
		if (size($childs) > 0)
			$childs = `parent -w $childs` ;	
		string $parents[] = `listRelatives -parent $joints[$i]` ;
		string $parent = $parents[0] ;
		string $aimTgt="" ;
		string $child ;
		for ($child in $childs)
		{
			if (nodeType($child) == "joint")
			{
				$aimTgt = $child ;
				break ;
			}
		}
		if ($aimTgt != "")
		{
			float $upVec[3] = {0,0,0} ;
			if ($doAuto)
			{
				float $posJ[3] = `xform -q -ws -rp $joints[$i]` ;
				float $posP[3] = $posJ ;
				if ($parent != "")
					$posP = `xform -q -ws -rp $parent` ;
				float $tol = 0.0001 ;	
				if ($parent == "" || (abs($posJ[0] - $posP[0]) <= $tol && abs($posJ[1] - $posP[1]) <= $tol && abs($posJ[2] - $posP[2]) <= $tol ))
				{
					string $aimChilds[] = `listRelatives -children $aimTgt` ;
					string $aimChild = "" ;
					string $child ;
					for ($child in $aimChilds)
					{
						if (nodeType($child) == "joint")
						{
							$aimChild = $child ;
							break ;
						}
					}    
					$upVec = cJO_getCrossDir($joints[$i], $a
