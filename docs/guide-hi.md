# हिंदी त्वरित मार्गदर्शिका

यह परियोजना अपने अधिकार वाले GX Titanium 2122A में reset के बाद छिपे LAN और
DHCP menu वापस दिखाने के लिए है। यह ISP authentication या किसी अन्य network
में unauthorized प्रवेश का साधन नहीं है।

## मुख्य निष्कर्ष

- Account का `display_mask` web menu की visibility नियंत्रित करता है।
- Full mask: `FF FF FF FF FF FF FF FF FF`
- केवल menu खोलने के लिए firmware flash आवश्यक नहीं है।

## सुरक्षित क्रम

1. अपने router से original `romfile.cfg` download करके दो backups रखें।
2. Patcher में वही username दें जिससे अभी login होता है।
3. Input और output के लिए अलग filenames रखें।
4. Verifier से `PASS` मिलने के बाद ही output upload करें।
5. Upgrade page में **romfile** विकल्प ही चुनें।
6. Writing/reboot के समय power बंद न करें।
7. सफलता के बाद fresh romfile दोबारा download करके सुरक्षित रखें।

किसी public issue में अपनी romfile, password, MAC, serial number, LOID, PLOAM,
PPPoE या ISP provisioning information कभी upload न करें।
