# Screen HUD 插件

这里维护已发布的 HTML 图层源码。用户可通过宿主插件库安装，也可以从 [Releases](https://github.com/alvinfunborn/screen-hud-plugins/releases) 下载 .hudplugin 后导入。

## 发布

在 [宿主仓](https://github.com/alvinfunborn/screen-hud) 执行 python sdk/hud.py check <插件路径> 和 python sdk/hud.py pack <插件路径> --out packages。核对清单、入口、版本和权限后即可分享文件。

需要在线分发时，将 <id>-X.Y.Z.hudplugin 上传至自己仓库的 vX.Y.Z Release。可选地向 [公共索引](https://github.com/alvinfunborn/screen-hud-registry) 提交仓库、版本、运行方式、API、标题、ID 和包内摘要。保持版本内容不可变，修正问题时提高版本号。请勿提交运行环境或用户数据。
