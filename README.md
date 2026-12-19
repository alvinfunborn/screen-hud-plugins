# Screen HUD 插件

这里维护 Screen HUD 插件源码。用户可通过宿主插件库安装，也可以从 [Releases](https://github.com/alvinfunborn/screen-hud-plugins/releases) 下载 .hudplugin 后导入。

## HelloWorld 与 FaceRecognition

- [HelloWorld](HelloWorld) 是 Screen HUD 1.1 随附的离线演示。问候语、颜色、字号和时间显示均可修改。无需读取屏幕。
- [FaceRecognition](FaceRecognition) 适用于 Windows x64 和 Screen HUD 1.1 或以上。在插件库连接 GitHub，安装后添加到场景，框选要处理的区域，下载组件，再启动。让输入和输出使用同一显示器，保留默认的居中锚点和 100% 图层缩放。
- 默认遮挡所有检测到的人脸。选择参考照片后只遮挡匹配的人脸。每张图片须有一张清晰人脸，图片无效或人脸过多会退回全遮挡并提示。参考图片的缩略图在本机保存，当前插件版本的所有场景共用。停止后可替换或清空，卸载会一起删除。
- 识别可能出错或延迟，遮挡无法保证隐私。录制可能排除图层，允许录制图层时遮罩也可能被重新采集。发布视频前请检查成片，勿将实时遮挡当作可靠脱敏。
- 使用 [OpenCV Zoo 的 YuNet](https://github.com/opencv/opencv_zoo/tree/48b10fa505aeb51fbd127fc60a5c660040e823b7/models/face_detection_yunet) 和 [SFace](https://github.com/opencv/opencv_zoo/tree/48b10fa505aeb51fbd127fc60a5c660040e823b7/models/face_recognition_sface)。模型和第三方依赖由各自的上游提供，遵循各自的许可。插件包不含照片、模型或运行环境。
- 本地开发时在宿主仓执行 `python sdk/hud.py resources <插件目录>` 获取校验过的资源。为插件目录的 Python 3.13 x64 虚拟环境安装清单中锁定的依赖后可用 `replay` 测试。参考图片由已安装版本的设置页提供。

## 发布

在 [宿主仓](https://github.com/alvinfunborn/screen-hud) 执行 python sdk/hud.py check <插件路径> 和 python sdk/hud.py pack <插件路径> --out packages。核对清单、入口、版本和权限后即可分享文件。

需要在线分发时，将 <id>-X.Y.Z.hudplugin 上传至自己仓库的 vX.Y.Z Release。可选地向 [公共索引](https://github.com/alvinfunborn/screen-hud-registry) 提交仓库、版本、运行方式、API、标题、ID 和包内摘要。保持版本内容不可变，修正问题时提高版本号。请勿提交运行环境或用户数据。
