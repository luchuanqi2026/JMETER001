@echo off
set JAVA_HOME=d:\Trae CN\JMETER\tools\jdk-17.0.19+10
set JMETER_HOME=d:\Trae CN\JMETER\tools\apache-jmeter-5.6.3
set PATH=%JAVA_HOME%\bin;%JMETER_HOME%\bin;%PATH%
echo JMeter CLI mode ready. Use: jmeter -n -t [test-plan.jmx] -l [results.jtl]
jmeter %*