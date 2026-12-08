(* ::Package:: *)

% Reproduce the workshop scatter plot . MATLAB R2020a+, base MATLAB .
root = fileparts(fileparts(mfilename('fullpath')));
data = readtable(fullfile(root,'data','figure2_observations . csv'));
assert(height(data) == 225 && numel(unique(data . Video)) == 225);
regimes = 0:3;
expectedCounts = [68 67 73 17];
assert(all(ismember(data . regime,regimes)));
markers = {'o','^','s','d'};
colors = [0 114 178; 213 94 0; 0 158 115; 204 121 167]/255;
fig = figure('Color','white','Position',[100 100 800 540]);
ax = axes(fig); hold(ax,'on');
for k = 1:numel(regimes)
    idx = data . regime == regimes(k);
    assert(sum(idx) == expectedCounts(k));
    scatter(ax,data . R0(idx),data . pa(idx),28,colors(k,:),markers{k}, ...
        'filled','DisplayName',num2str(regimes(k)));
end
xlabel(ax,'R0 (\[Micro]m)'); ylabel(ax,'pa (kPa)');
lgd = legend(ax,'Location','best'); title(lgd,'regime');
box(ax,'off');
outputDir = fullfile(root,'outputs');
if ~isfolder(outputDir), mkdir(outputDir); end
exportgraphics(fig,fullfile(outputDir,'figure2_matlab . png'),'Resolution',180);
