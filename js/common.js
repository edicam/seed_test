import { ComfyApp, app } from "../../scripts/app.js";
import { api } from "../../scripts/api.js";

app.registerExtension({
	name: "Comfy.test222.img",

	nodeCreated(node, app) {
		if(node.title == "imageSenderPS222"){
			let k = node.title;
			let k2 = node.widgets[1];
			let k3 = k2.name;
			let k4 = k2.value;
			let k5 = app.#graph.state.lastNodeId;
			k2.value = (k5+1).toString();
			let bp = 0;
		}
	},
})	