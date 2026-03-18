const { app, BrowserWindow } = require('electron');
const { spawn } = require('child_process');
const screenshot = require('screenshot-desktop');

let win;

function createWindow(){

win = new BrowserWindow({
width:800,
height:600,
webPreferences:{
nodeIntegration:true
}
});

win.loadFile("index.html");

}

app.whenReady().then(()=>{

createWindow();

const python = spawn("py",["-3.10","gesture.py"]);

python.stdout.on("data",async(data)=>{

const message=data.toString();

if(message.includes("SWIPE_RIGHT")){

const imgPath="screenshot_"+Date.now()+".png";

await screenshot({filename:imgPath});

console.log("Screenshot taken");

}

});

});