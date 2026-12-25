"""Erzeugt manifest.xml fuer das PowerPoint-Add-in. Aufruf: python3 bau_manifest.py https://NAME.github.io/REPO"""
import sys, os
u=sys.argv[1].rstrip('/'); assert u.startswith('https://')
x=f'''<?xml version="1.0" encoding="UTF-8"?>
<OfficeApp xmlns="http://schemas.microsoft.com/office/appforoffice/1.1" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:type="ContentApp">
  <Id>7d0f4c1e-5b0a-4f0e-9c55-2f6a3f1b7a10</Id>
  <Version>1.0.0.0</Version>
  <ProviderName>Physik-Applets</ProviderName>
  <DefaultLocale>de-DE</DefaultLocale>
  <DisplayName DefaultValue="Physik-Applets"/>
  <Description DefaultValue="Zeigt eigene Physik-Applets direkt auf der Folie."/>
  <IconUrl DefaultValue="{u}/icon-32.png"/>
  <HighResolutionIconUrl DefaultValue="{u}/icon-64.png"/>
  <SupportUrl DefaultValue="{u}/index.html"/>
  <Hosts><Host Name="Presentation"/></Hosts>
  <DefaultSettings>
    <SourceLocation DefaultValue="{u}/index.html"/>
    <RequestedWidth>900</RequestedWidth>
    <RequestedHeight>560</RequestedHeight>
  </DefaultSettings>
  <Permissions>ReadWriteDocument</Permissions>
</OfficeApp>
'''
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'manifest.xml'),'w',encoding='utf-8').write(x)
